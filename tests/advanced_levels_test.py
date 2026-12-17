
"""Regressão da integração dos níveis: fontes, aulas, quiz, treino, prova e progresso."""
import argparse,asyncio
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
async def main(first,last):
 errors=[];out=ROOT/'tests/out';out.mkdir(exist_ok=True)
 async with async_playwright() as p:
  b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
  pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
  pg.on('pageerror',lambda e:errors.append(str(e)))
  await pg.goto((ROOT/'index.html').as_uri()+'?test')
  await pg.evaluate("()=>{T.S.pin='1234';T.S.name='Teste';T.S.les.notas=1;T.S.xp=[{n:31,w:'Antes',d:'2026-01-01'}];T.S.streakSeen=new Date().toISOString().slice(0,10)}")
  total=await pg.evaluate('T.BLOCKS.length')
  assert await pg.evaluate("avNotes('Cb4','e')[0].m===59 && avNotes('B#3','d')[0].m===60")
  assert await pg.evaluate("T.LES.blDb.b().find(s=>s.t==='play').ev[0].k.map(n=>n.m).join(',')==='53,59,63,68,73'")

  for lv in range(first,min(last,total)+1):
   await pg.evaluate("(lv)=>{T.S.block=lv;T.S.lv[lv]='2026-01-01';T.A.go('home')}",lv)
   await pg.screenshot(path=str(out/f'nivel-{lv}-trilha.png'))
   ids=await pg.evaluate(f'T.BLOCKS[{lv-1}].l')
   assert len(ids)>=3
   for id in ids:
    source=await pg.evaluate('(id)=>T.LES[id].source',id)
    research=id in ['arpInicio','hanon1','hanon2','bl12','balancoJazz']
    if research:
     assert source.count('https://')>=2,source
    else:
     assert '_resumos/' in source
     assert (ROOT/'docs/Modelos'/source[:source.index('.md')+3]).exists(),source
    await pg.evaluate('(id)=>openNode("l:"+id)',id)
    meta=await pg.evaluate("""()=>{
     const steps=T.UI.les.steps,cards=steps[0].cards,ev=steps.flatMap(s=>s.ev||[]);
     return{question:cards.some(c=>c.q),sum:cards.at(-1).sum?.length||0,sound:cards.some(c=>c.snd),pass:steps.some(s=>s.pass),bad:ev.some(e=>e.k.some(n=>!Number.isFinite(n.m)||n.m<0||n.m>127||n.f!==0)),play:steps.findIndex(s=>s.t==='play')};
    }""")
    assert meta['question'] and meta['sum']>=3 and meta['sound'] and meta['pass'],(id,meta)
    if id not in ['arpInicio','hanon1','hanon2']:assert not meta['bad'],(id,meta)
    else:assert await pg.evaluate("T.UI.les.steps.flatMap(s=>s.ev||[]).every(e=>e.k.every(n=>Number.isFinite(n.m)&&n.m>=0&&n.m<=127&&n.f>=1&&n.f<=5))"),id
    if id=='formaImp':
     assert await pg.evaluate("(()=>{const c=T.UI.les.steps[0].cards.filter(c=>c.rhythm);return c.length>=2 && c.every(x=>x.rhythm.join(',')==='0.5,0.5,0.5,1.5')})()")
     await pg.evaluate("()=>{const L=T.UI.les;L.ci=L.steps[0].cards.findIndex(c=>c.rhythm);T.A.aplay();L.ci=0}")
    await pg.screenshot(path=str(out/f'nivel-{lv}-{id}-aula.png'))
    await pg.evaluate("()=>{const L=T.UI.les;L.ci=L.steps[0].cards.findIndex(c=>c.q);render()}")
    await pg.evaluate("()=>{const q=T.UI.les.steps[0].cards[T.UI.les.ci].q;T.A.aans(String(q.opts.findIndex(x=>x!==q.a)))}")
    await pg.wait_for_timeout(650)
    await pg.screenshot(path=str(out/f'nivel-{lv}-{id}-pergunta-erro.png'))
    await pg.evaluate("()=>{const L=T.UI.les;L.ci=L.steps[0].cards.length-1;L.ca=null;render()}")
    await pg.screenshot(path=str(out/f'nivel-{lv}-{id}-resumo.png'))
    if meta['play']>=0:
     await pg.evaluate("(idx)=>{T.UI.les.i=idx;setStep();render()}",meta['play'])
     if id not in ['arpInicio','hanon1','hanon2','balancoJazz']:
      assert await pg.evaluate("T.P.ev.every(e=>e.d===4)")
      assert await pg.locator('#ro1 .cn').evaluate("e=>{const r=e.getBoundingClientRect();return r.width>30 && r.right<=innerWidth && r.left>=0}")

     await pg.screenshot(path=str(out/f'nivel-{lv}-{id}-player.png'))
     if id==ids[0]:
      await pg.evaluate('T.A.pgo()');await pg.wait_for_timeout(4300)
      assert await pg.locator('#kbw .hit').count()>0
      await pg.screenshot(path=str(out/f'nivel-{lv}-tocando.png'))
      await pg.evaluate('T.A.pstop()')
    await pg.evaluate('T.A.home()')
   await pg.evaluate('openNode("q")')
   qs=await pg.evaluate('T.UI.les.quiz.qs')
   assert len(qs)==10 and all(q['a'] in q['opts'] and len(set(q['opts']))==len(q['opts']) for q in qs)
   assert sum(q['type']=='txt' for q in qs)>=8
   await pg.screenshot(path=str(out/f'nivel-{lv}-quiz.png'))
   for _ in range(10):
    await pg.evaluate("()=>{const q=T.UI.les.quiz.qs[T.UI.les.quiz.i];T.A.qans(String(q.opts.indexOf(q.a)));T.A.qnext()}")
   assert await pg.evaluate(f'T.S.quiz[{lv}]>=80')
   await pg.evaluate('T.A.home();openNode("d")')
   assert await pg.evaluate('T.UI.les.steps.length>=3')
   await pg.screenshot(path=str(out/f'nivel-{lv}-treino.png'))
   await pg.evaluate("T.A.go('prova')")
   await pg.screenshot(path=str(out/f'nivel-{lv}-prova.png'))
   assert await pg.evaluate("document.documentElement.scrollWidth<=innerWidth")
  assert await pg.evaluate("T.S.les.notas===1 && T.S.xp[0].n===31 && !!T.S.prizes[20]")
  if total==20 and last>=20:
   await pg.wait_for_timeout(300)
   await pg.evaluate("()=>{T.S.block=20;passLevel()}")
   await pg.wait_for_timeout(300)
   assert await pg.evaluate('T.S.block===21')
   await pg.click('#modal [data-act=finishprac]')
   await pg.wait_for_timeout(300)
   assert await pg.locator('h1').inner_text()=='Praticar'
   await pg.evaluate("T.A.go('prova')")
   await pg.wait_for_timeout(300)
   assert await pg.get_by_role('heading',name='Fim da trilha').count()==1
   await pg.screenshot(path=str(out/'nivel-20-concluido.png'))
   await pg.evaluate("()=>{T.A.go('prac');T.A.popen('aco');T.A.pitem('showV')}")
   assert await pg.locator('.prac .hs .on').evaluate("e=>{const r=e.getBoundingClientRect(),p=e.parentElement.getBoundingClientRect();return r.left>=p.left-1 && r.right<=p.right+1}")
   assert await pg.evaluate("document.querySelector('#kbw').getBoundingClientRect().bottom<=document.querySelector('.dock').getBoundingClientRect().top")
   await pg.screenshot(path=str(out/'praticar-nivel20-selecionado.png'))
  assert not errors,errors
  await b.close()
 print(f'ok: níveis {first}–{min(last,total)}, fontes e progresso anterior preservados')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--first',type=int,default=11);a.add_argument('--last',type=int,default=20);q=a.parse_args();asyncio.run(main(q.first,q.last))
