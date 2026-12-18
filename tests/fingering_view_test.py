"""Regressão: o teclado de baixo mostra os dedos da posição da vez (Hanon muda de dedo no 2º compasso),
a tecla acesa assume a cor da mão que toca e nenhuma lição tem tecla com dois dedos na mesma posição."""
import asyncio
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
  await pg.evaluate("s=>localStorage.setItem('trilha-teclado-v1',JSON.stringify(s))",{'v':1,'name':'Teste','pin':'1234','block':20,'les':{}})
  await pg.reload()
  # Nenhum passo de nenhuma lição pode desenhar a mesma tecla com dois dedos na mesma posição.
  bad=await pg.evaluate("""()=>{const out=[];
   const chk=(id,ev,kind)=>{if(!ev||!ev.length||kind==='chord')return;T.setupPlayer({ev,bpm:60,kind});
    T.P.ev.forEach((e,i)=>e.k.forEach(n=>{const q=T.P.gmk[T.P.gi[i]][n.m];if(!q||q.f!==n.f)out.push(id+':'+i+':'+n.m)}))};
   for(const id of Object.keys(T.LES)){const L=T.LES[id];if(!L.b)continue;(L.b()||[]).forEach(s=>s&&s.ev&&chk(id,s.ev,s.kind));if(L.tr){const x=L.tr();chk(id,x.ev,x.kind)}}
   return out}""")
  assert not bad,bad[:10]
  # Hanon 1 no Praticar: antes de tocar, só a 1ª posição (Dó1 Mi2 Fá3 Sol4 Lá5), sem o Ré nem o Si do 2º compasso.
  await pg.evaluate("T.A.go('prac')")
  await pg.click('[data-act=pview][data-arg=fall]')
  await pg.evaluate("T.A.popen('aq');T.A.pitem('hanon1')")
  dots="()=>Object.fromEntries([...document.querySelectorAll('#kbw [id^=k]')].map(k=>[k.id,(k.querySelector('.kd text')||{}).textContent]).filter(x=>x[1]))"
  assert await pg.evaluate(dots)=={'k48':'1','k52':'2','k53':'3','k55':'4','k57':'5'},await pg.evaluate(dots)
  assert await pg.evaluate("T.P.gmk.length===2 && T.P.gi[7]===0 && T.P.gi[8]===1")
  await pg.screenshot(path=str(OUT/'hanon1-posicao1.png'))
  bigX="()=>Math.round(document.querySelector('#ro1 b').getBoundingClientRect().left)"
  x0=await pg.evaluate(bigX)
  # Na última nota da 1ª posição, o teclado já mostra a tecla de entrada da próxima (Ré 1).
  await pg.evaluate("T.A.ptoggle()")
  await pg.wait_for_function("T.P.cur===7",timeout=15000,polling=20)
  assert (await pg.evaluate(dots)).get('k50')=='1',await pg.evaluate(dots)
  # Durante a execução, no 2º compasso o teclado já está na 2ª posição (Ré1 Fá2 Sol3 Lá4 Si5).
  await pg.wait_for_function("T.P.cur>=9 && T.P.cur<15",timeout=15000,polling=20)
  assert await pg.evaluate(dots)=={'k50':'1','k53':'2','k55':'3','k57':'4','k59':'5'},await pg.evaluate(dots)
  # A nota grande não muda de lugar entre parado ("primeira") e tocando ("agora").
  assert await pg.evaluate(bigX)==x0,(x0,await pg.evaluate(bigX))
  await pg.screenshot(path=str(OUT/'hanon1-posicao2.png'))
  # Na volta para o 1º compasso, o Dó de entrada já tem nome e dedo no teclado.
  await pg.wait_for_function("T.P.cur===15",timeout=15000,polling=20)
  assert (await pg.evaluate(dots)).get('k48')=='1',await pg.evaluate(dots)
  await pg.screenshot(path=str(OUT/'hanon1-volta.png'))
  await pg.evaluate("T.A.ptoggle()")
  assert await pg.evaluate(dots)=={'k48':'1','k52':'2','k53':'3','k55':'4','k57':'5'},await pg.evaluate(dots)
  # Escala de Dó com duas mãos: no alto, o Dó central é da esquerda e acende azul.
  await pg.evaluate("T.A.popen('esc');T.A.pitem('escC')")
  await pg.evaluate("T.A.ptoggle()")
  await pg.wait_for_function("T.P.cur===7",timeout=20000)
  assert await pg.evaluate("document.querySelector('#k60 .kd').classList.contains('le') && document.querySelector('#k72 .kd:not(.le)')!==null")
  await pg.wait_for_function("T.P.cur===14",timeout=20000)
  assert await pg.evaluate("!document.querySelector('#k60 .kd').classList.contains('le')")
  await pg.evaluate("T.A.ptoggle()")
  await b.close()
 assert not errors,errors
 print('ok: posições do Hanon, cor da mão na tecla acesa e nenhum dedo duplicado em todas as lições')
asyncio.run(main())
