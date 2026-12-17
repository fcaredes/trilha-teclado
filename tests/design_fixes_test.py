"""Estados do player, legibilidade, feedback e conclusão em 390×844."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'tests/out/design'

async def main():
    OUT.mkdir(parents=True,exist_ok=True)
    errors=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        page=await browser.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        page.on('pageerror',lambda e:errors.append(str(e)))
        await page.goto((ROOT/'index.html').as_uri()+'?test')
        await page.evaluate("()=>{T.S.pin='1234';T.S.name='Teste';T.S.block=20;T.S.view='score';T.S.streakSeen=new Date().toISOString().slice(0,10)}")
        async def shot(name):
            await page.screenshot(path=str(OUT/(name+'.png')))
        async def player(id):
            await page.evaluate("id=>{openNode('l:'+id);let n=0;while(T.UI.les.steps[T.UI.les.i].t!=='play'&&n++<50)nextStep()}",id)
        await player('iiFa')
        assert await page.locator('.fall.score').is_visible()
        assert not (await page.locator('.nxt').inner_text()).strip().endswith(('·','•'))
        assert '60 bpm' in await page.locator('.spec').inner_text()
        await shot('partitura-parada')
        await page.evaluate('T.A.pgo()')
        await page.wait_for_timeout(4700)
        assert 'troca' in await page.locator('#nt').inner_text()
        colors=await page.locator('#kbw .hit .kd circle').evaluate_all("es=>es.map(e=>getComputedStyle(e).fill)")
        assert 'rgb(28, 126, 214)' in colors and 'rgb(234, 88, 12)' in colors,colors
        sizes=await page.locator('#kbw .kn').evaluate_all("es=>es.map(e=>parseFloat(getComputedStyle(e).fontSize)*e.getScreenCTM().a)")
        assert min(sizes)>=12.99,sizes
        await shot('partitura-tocando')
        await page.evaluate('T.A.pstop()')
        await player('escC')
        text=await page.evaluate("""()=>{const cv=document.querySelector('#fcv'),ctx=cv.getContext('2d'),old=ctx.fillText,labels=[];ctx.fillText=function(t,...a){labels.push(t);return old.call(this,t,...a)};fallStill();ctx.fillText=old;return labels}""")
        assert 'Mão direita' in text and 'Mão esquerda' not in text,text
        await shot('partitura-uma-mao')
        await page.evaluate("openNode('l:vg5')")
        assert 'Aqui o material não marca os dedos: use os que ficarem confortáveis.' in await page.locator('.abub').inner_text()
        await shot('aviso-dedos')
        await page.evaluate("()=>{const L=T.UI.les;L.ci=L.steps[0].cards.findIndex(c=>c.q);render()}")
        assert await page.locator('.avis svg.kb').count()>0
        await shot('pergunta-com-exemplo')
        for correct in [False,True]:
            await page.evaluate("correct=>{const L=T.UI.les,q=L.steps[0].cards[L.ci].q;L.ca=null;T.A.aans(String(q.opts.findIndex(x=>correct?x===q.a:x!==q.a)))}",correct)
            await page.wait_for_timeout(800)
            assert await page.locator('#act>div').evaluate("e=>getComputedStyle(e).opacity==='1'")
            assert await page.locator('#act .btn').evaluate("e=>getComputedStyle(e).opacity==='1'")
            await shot('resposta-certa' if correct else 'resposta-erro')
        await page.evaluate("()=>{T.A.home();T.A.go('prac')}")
        assert 'Ver as notas como:' in await page.locator('body').inner_text()
        await shot('praticar-seletor')
        await page.evaluate("T.A.popen('aco')")
        await shot('praticar-chips')
        await page.evaluate("()=>{T.A.pexit();T.S.met.sub=4;T.A.go('met')}")
        await shot('metronomo')
        assert '4 sons por batida' in await page.locator('.metstage').inner_text()
        assert await page.locator('.mettap').evaluate('e=>e.getBoundingClientRect().height>=48')
        await page.evaluate("()=>{T.A.go('prova')}")
        assert await page.locator('.card').nth(1).locator('li').count()==4
        await page.locator('.card').nth(1).scroll_into_view_if_needed()
        await shot('prova-20')
        await page.evaluate("()=>{T.A.home();openNode('l:dedos')}")
        await shot('maos')
        await page.set_viewport_size({'width':780,'height':1688})
        await shot('maos-2x')
        await page.set_viewport_size({'width':390,'height':844})
        # Uma página nova isola a aprovação dos gestos de voltar exercitados acima.
        page=await browser.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        page.on('pageerror',lambda e:errors.append(str(e)))
        await page.goto((ROOT/'index.html').as_uri()+'?test')
        await page.evaluate("()=>{T.S.pin='1234';T.S.block=20;passLevel()}")
        await page.wait_for_timeout(300)
        await shot('fim-comemoracao')
        assert await page.locator('#modal').get_by_role('heading',name='Fim da trilha').count()==1
        await page.wait_for_timeout(1400)
        assert await page.locator('.conf').count()==0
        await page.evaluate('T.A.close()')
        await page.wait_for_timeout(150)
        await page.locator('.trailfinish').scroll_into_view_if_needed()
        await shot('fim-trilha')
        assert await page.locator('.trailfinish .btn').is_visible()
        await page.locator('.trailfinish .btn').click()
        assert await page.locator('h1').inner_text()=='Praticar'
        assert not errors,errors
        await browser.close()
    print('ok: design do player, pauta, mãos, feedback e conclusão')

asyncio.run(main())
