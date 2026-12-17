"""Notas das fontes, sustento do baixo e integração do conteúdo dos cursos."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'tests/out/cursos'

async def main():
    OUT.mkdir(parents=True,exist_ok=True)
    errors=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        page=await browser.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        page.on('pageerror',lambda e:errors.append(str(e)))
        await page.goto((ROOT/'index.html').as_uri()+'?test')
        await page.evaluate("()=>{T.S.pin='1234';T.S.name='Teste';T.S.block=20}")
        assert await page.evaluate("T.LES.campom.b().filter(s=>s.ev).flatMap(s=>s.ev).some(e=>e.ch==='E7') && T.LES.campom.tr().ev.some(e=>e.ch==='E7')")
        assert await page.evaluate("T.LES.add9.tr().ev[1].k.filter(n=>n.h==='d').map(n=>n.m).join(',')==='67,69,71,74'")
        assert await page.evaluate("T.LES.set7M.tr().ev[1].k.filter(n=>n.h==='d').map(n=>n.m).join(',')==='65,69,72,76'")
        for id in ['maior','inv','invm','baixo','add9','sus4','set7','set7M','campo','campoG','campom','q4M','q4m','q47','ac1','ac2','ac3','ac4','ac5']:
            assert await page.evaluate("id=>T.LES[id].b().filter(s=>s.ev).flatMap(s=>s.ev).every(e=>e.k.every(n=>n.f===0))",id),id
        for id in ['pM','pm','bl']:
            assert await page.evaluate("id=>T.LES[id].tr().ev.every(e=>e.k.every(n=>n.f===0))",id),id
        assert await page.evaluate("avEvent('neoDsus').k.map(n=>n.m).join(',')==='50,57,60,64,67'")
        assert await page.evaluate("avEvent('neoCm').k.map(n=>n.m).join(',')==='55,60,65,70,75'")
        assert await page.evaluate("avEvent('vaBsus').k.map(n=>n.m).join(',')==='47,52,57,61'")
        # The low C attacks once while the right hand marks four beats.
        await page.evaluate("""()=>{window.lowAttacks=[];const old=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(...a){if(this.frequency.value>130&&this.frequency.value<132)lowAttacks.push(a[0]);return old.apply(this,a)};
         openNode('l:ac2');while(T.UI.les.steps[T.UI.les.i].t!=='play')nextStep();T.P.bpm=240;T.P.demo=true;T.A.pgo()}""")
        await page.wait_for_timeout(2300)
        assert await page.evaluate('lowAttacks.length')==1
        segments=await page.evaluate("T.scoreSegments().filter(s=>s.at<4).map(s=>({len:s.len,h:s.e.k[0]?.h}))")
        assert sum(s['h']=='e' and s['len']==4 for s in segments)==1,segments
        assert sum(s['h']=='d' and s['len']==1 for s in segments)==4,segments
        await page.screenshot(path=str(OUT/'baixo-segura-direita-marca.png'))
        await page.evaluate('T.A.pstop()')
        for id,level in [('neoA',12),('neoB',12),('neoBase',12),('louvorVA',13),('preparaHG',18)]:
            await page.evaluate("([id,lv])=>{T.S.block=lv;openNode('l:'+id)}",[id,level])
            cards=await page.evaluate('T.UI.les.steps[0].cards')
            assert cards[-1]['sum'] and any(c.get('q') for c in cards)
            assert await page.evaluate("T.UI.les.steps.some(s=>s.t==='play'&&s.pass===1)")
            await page.screenshot(path=str(OUT/(id+'-aula.png')))
            await page.evaluate("()=>{while(T.UI.les.steps[T.UI.les.i].t!=='play')nextStep()}")
            await page.screenshot(path=str(OUT/(id+'-pratica.png')))
            await page.evaluate("T.A.home();openNode('q')")
            assert await page.evaluate('T.UI.les.quiz.qs.length===10')
            await page.evaluate("T.A.home();openNode('d')")
            assert await page.evaluate('T.UI.les.steps.length>=3')
            await page.evaluate("T.A.go('prova')")
            assert await page.locator('body').evaluate('e=>e.scrollWidth<=innerWidth')
        assert not errors,errors
        await browser.close()
    print('ok: fontes dos cursos, dedos ausentes, notas, baixo sustentado, quiz, treino e prova')

asyncio.run(main())
