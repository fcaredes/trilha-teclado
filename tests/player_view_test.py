"""Regressão da visualização: preferência, progresso antigo, execução e notas."""
import asyncio,json,os
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'tests/out'
URL=(ROOT/'index.html').as_uri()+'?test'
async def main():
 errors=[];OUT.mkdir(exist_ok=True)
 async with async_playwright() as p:
  b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
  pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
  pg.on('pageerror',lambda e:errors.append(str(e)))
  await pg.goto(URL)
  old={'v':1,'name':'Teste','pin':'1234','block':5,'xp':[{'n':37,'w':'Anterior','d':'2026-01-01'}],'les':{'notas':1},'lv':{'1':'2026-01-01','5':'2026-01-03'}}
  await pg.evaluate("s=>localStorage.setItem('trilha-teclado-v1',JSON.stringify(s))",old)
  await pg.reload()
  assert await pg.evaluate("T.S.view===null && T.S.xp[0].n===37 && T.S.les.notas===1")
  async def player(id):
   await pg.evaluate("(id)=>{openNode('l:'+id);let guard=0;while(T.UI.les.steps[T.UI.les.i].t!=='play'&&guard++<30)nextStep()}",id)
  await player('escC')
  assert await pg.evaluate("T.visualMode()==='fall'")
  await pg.screenshot(path=str(OUT/'player-cascata-parado.png'))
  await player('set7M')
  assert await pg.evaluate("T.visualMode()==='score'")
  await pg.screenshot(path=str(OUT/'player-partitura-parado.png'))
  await pg.evaluate("T.A.pgo()")
  await pg.wait_for_timeout(4600)
  assert await pg.locator('#kbw .hit').count()>0
  await pg.screenshot(path=str(OUT/'player-partitura-tocando.png'))
  pos=await pg.evaluate("({t0:T.P.t0,cur:T.P.cur})")
  await pg.click('[data-act=pview][data-arg=fall]')
  assert await pg.evaluate("(v)=>T.P.t0===v.t0 && document.querySelector('#ptg')===null",pos)
  assert await pg.evaluate("T.S.view==='fall' && !!document.querySelector('.les.going')")
  await pg.screenshot(path=str(OUT/'player-cascata-tocando.png'))
  await pg.evaluate("T.A.pstop();T.A.go('prac')")
  await pg.screenshot(path=str(OUT/'praticar-visualizacao.png'))
  await pg.click('[data-act=pview][data-arg=score]')
  await pg.evaluate("T.A.popen('esc')")
  await pg.screenshot(path=str(OUT/'praticar-partitura-parado.png'))
  await pg.evaluate("T.A.ptoggle()")
  await pg.wait_for_timeout(4500)
  await pg.screenshot(path=str(OUT/'praticar-partitura-tocando.png'))
  await pg.evaluate("T.A.ptoggle()")
  await pg.reload()
  assert await pg.evaluate("T.S.view==='score' && T.S.xp[0].n===37 && T.S.les.notas===1")
  # Linhas e grafias: Dó4 fica numa linha suplementar sob a clave de sol.
  assert await pg.evaluate("T.scorePitch({m:60,nm:'Dó'}).step===28")
  assert await pg.evaluate("T.scorePitch({m:70,nm:'Si♭'}).step===34 && T.scorePitch({m:70,nm:'Si♭'}).acc==='♭'")
  assert await pg.evaluate("T.scorePitch({m:59,nm:'Dó♭'}).step===28")
  assert await pg.evaluate("T.scoreValue(4).whole && T.scoreValue(2).open && !T.scoreValue(1).open && T.scoreValue(.5).flags===1 && T.scoreValue(.25).flags===2 && T.scoreValue(1.5).dot")
  # Sem movimento contínuo: duas pautas e teclado continuam disponíveis.
  await pg.emulate_media(reduced_motion='reduce')
  await player('set7M')
  await pg.evaluate("T.A.pgo()");await pg.wait_for_timeout(4300)
  await pg.screenshot(path=str(OUT/'partitura-movimento-reduzido.png'))
  assert await pg.locator('#fcv').count()==1
  assert await pg.locator('#kbw .hit').count()>0
  await pg.evaluate("T.A.pstop()")
  assert not errors,errors
  await b.close()
 print('ok: visualização, execução, progresso antigo e preferência persistente')
if __name__=='__main__':asyncio.run(main())
