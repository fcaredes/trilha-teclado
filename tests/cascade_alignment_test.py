
"""Verifica a barra da cascata contra o centro real da tecla SVG."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
  pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
  errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
  await pg.goto((ROOT/'index.html').as_uri()+'?test')
  await pg.evaluate("()=>{T.S.pin='1234';T.S.block=10;T.S.view='fall'}")
  for width,height in [(390,844),(844,390),(320,740)]:
   await pg.set_viewport_size({'width':width,'height':height})
   for id in ['cinco','escC','set7M','baixo','arp']:
    await pg.evaluate("(id)=>{openNode('l:'+id);let g=0;while(T.UI.les.steps[T.UI.les.i].t!=='play'&&g++<40)nextStep()}",id)
    await pg.evaluate("document.querySelector('.les').classList.add('going');fallStill()")
    result=await pg.evaluate("""()=>{
     const cv=document.querySelector('#fcv'),r=cv.getBoundingClientRect(),d=devicePixelRatio,svg=document.querySelector('#kbw svg'),ctm=svg.getScreenCTM();
     let worst=0;
     for(const n of T.P.ev.flatMap(e=>e.k)){
      const key=document.querySelector('#k'+n.m+' rect'),pt=svg.createSVGPoint();pt.x=+key.getAttribute('x')+(+key.getAttribute('width'))/2;pt.y=22;
      const center=pt.matrixTransform(ctm).x-r.left,k=T.fallKey(n.m);worst=Math.max(worst,Math.abs(center-(k.x+k.w/2)/d));
     }
     T.P.t0=0;fallDraw(4*60/T.P.bpm+.15);
     const ctx=cv.getContext('2d'),e=T.P.ev[0];
     const ink=e.k.map(n=>{const k=T.fallKey(n.m);let hits=0;for(let x=Math.ceil(k.x+4*d);x<k.x+k.w-4*d;x++)for(let y=cv.height-30*d;y<cv.height-6*d;y++){const z=ctx.getImageData(x,y,1,1).data;if(z[3]>0&&(n.h==='e'?z[2]>z[0]+40:z[0]>z[2]+40))hits++}return hits>0});
     return {worst,ink};
    }""")
    assert result['worst']<.1,(width,id,result)
    assert all(result['ink']),(width,id,result)
    if width==390:await pg.screenshot(path=str(ROOT/'tests/out'/('cascata-alinhada-'+id+'.png')))
  assert not errors,errors
  await b.close()
 print('ok: barras alinhadas ao SVG em 3 tamanhos e 5 exercícios')
if __name__=='__main__':asyncio.run(main())
