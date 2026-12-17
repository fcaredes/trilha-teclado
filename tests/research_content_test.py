"""Padrões externos: notas, dedos, figuras, compasso, áudio e créditos."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'tests/out/pesquisa'

async def main():
    OUT.mkdir(parents=True,exist_ok=True)
    errors=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        page=await browser.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        page.on('pageerror',lambda e:errors.append(str(e)))
        await page.goto((ROOT/'index.html').as_uri()+'?test')
        await page.evaluate('document.fonts.ready')
        await page.evaluate("()=>{T.S.pin='1234';T.S.name='Teste';T.S.block=20;T.S.view='score'}")
        for which,notes,rf,lf in [
            (1,[48,52,53,55,57,55,53,52,50,53,55,57,59,57,55,53],[1,2,3,4,5,4,3,2],[5,4,3,2,1,2,3,4]),
            (2,[48,52,57,55,53,55,53,52,50,53,59,57,55,57,55,53],[1,2,5,4,3,4,3,2],[5,3,1,2,3,2,3,4])
        ]:
            events=await page.evaluate("n=>hanonEv(n,'j')",which)
            assert len(events)==16
            assert [e['k'][0]['m'] for e in events]==notes
            assert [e['k'][1]['m'] for e in events]==[n-12 for n in notes]
            assert all(n['m']%12 in [0,2,4,5,7,9,11] for e in events for n in e['k'])
            assert [e['k'][0]['f'] for e in events]==rf*2
            assert [e['k'][1]['f'] for e in events]==lf*2
            assert all(e['d']==1 for e in events)
        assert await page.evaluate("arpEv().map(e=>e.k[0].m).join(',')==='60,64,67,72,67,64,60'")
        assert await page.evaluate("arpEv('e').map(e=>e.k[0].f).join(',')==='5,4,2,1,2,4,5'")
        assert await page.evaluate("arpEv().map(e=>e.d/2).join(',')==='0.5,0.5,0.5,0.5,0.5,0.5,1'")
        assert await page.evaluate("T.LES.bl12.tr().ev.map(e=>e.ch).join(',')==='C7,C7,C7,C7,F7,F7,C7,C7,G7,F7,C7,C7'")
        assert await page.evaluate("T.LES.bl12.tr().ev.every(e=>e.d===4&&e.k.every(n=>n.f===0))")
        assert await page.evaluate("['neoA','neoB','neoBase'].every(id=>T.LES[id].tr().ev.every(e=>e.d===4))")
        for id in ['arpInicio','hanon1','hanon2','bl12','balancoJazz']:
            await page.evaluate("id=>openNode('l:'+id)",id)
            assert await page.locator('.source-line').is_visible(),id
            assert await page.evaluate("T.UI.les.steps[0].cards.some(c=>c.q&&c.mk)")
            assert await page.evaluate("T.UI.les.steps.some(s=>s.pass===1)")
            await page.screenshot(path=str(OUT/(id+'-aula.png')))
            await page.evaluate("()=>{while(T.UI.les.steps[T.UI.les.i].t!=='play')nextStep()}")
            assert await page.locator('.fall.score').is_visible()
            await page.screenshot(path=str(OUT/(id+'-parado.png')))
            if id in ['arpInicio','hanon1','hanon2']:
                assert await page.locator('#kbw').evaluate("e=>e.getBoundingClientRect().bottom<=document.querySelector('#act').getBoundingClientRect().top"),id
            if id.startswith('hanon'):
                assert await page.evaluate("T.P.meter==='2/4'&&T.P.bar===2&&T.P.tl.length/T.P.sub===4")
                segments=await page.evaluate("T.scoreSegments().map(s=>({at:s.at,len:s.len}))")
                assert len(segments)==16 and all(s['len']==.25 for s in segments)
                assert segments[8]['at']==2
                await page.evaluate('T.A.pgo()')
                await page.wait_for_function('T.P.cur>=0',timeout=15000)
                assert await page.locator('#kbw .hit').count()>0
                assert await page.locator('#beats i:visible').count()==2
                await page.screenshot(path=str(OUT/(id+'-tocando.png')))
                await page.evaluate('T.A.pstop()')
                await page.evaluate("()=>{const L=T.UI.les;L.i=L.steps.findIndex(s=>s.t==='play'&&s.ex.includes('juntas'));setStep();render()}")
                await page.screenshot(path=str(OUT/(id+'-duas-maos.png')))
                await page.evaluate('playerStep(4*T.P.sub+9)')
                assert await page.locator('#k53 .kd text').text_content()=='2'
                if id=='hanon1':assert await page.locator('#k41 .kd text').text_content()=='4'
                await page.evaluate('T.P.t0=0;fallDraw((4*T.P.sub+9)*60/T.P.bpm/T.P.sub)')
                await page.screenshot(path=str(OUT/(id+'-dedos-segundo-compasso.png')))
            if id=='balancoJazz':
                segments=await page.evaluate("T.scoreSegments().filter(s=>s.at<4).map(s=>({at:s.at,len:s.len,notes:s.e.k.length}))")
                assert any(s['at']==1 and s['len']==.5 and not s['notes'] for s in segments),segments
                assert any(s['at']==1.5 and s['notes'] for s in segments),segments
                # Oscilador fundamental de Lá3: dois ataques reais, sem repetir no tempo 3.
                await page.evaluate("""()=>{window.a3=[];const old=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(...a){if(this.frequency.value>219&&this.frequency.value<221)a3.push(a[0]);return old.apply(this,a)};T.P.bpm=240;T.P.demo=true;T.A.pgo()}""")
                await page.wait_for_function('T.P.cur>=4',timeout=10000)
                attacks=await page.evaluate('a3')
                # O Dsus9 seguinte também contém Lá3: separe o primeiro compasso.
                first_bar=[t for t in attacks if t<attacks[0]+.99]
                assert len(first_bar)==2 and abs(first_bar[1]-first_bar[0]-.375)<.01,attacks
                await page.evaluate('T.A.pstop()')
            await page.evaluate('T.A.lessoncredits()')
            assert await page.locator('#modal a[href^="https://"]').count()==9
            await page.screenshot(path=str(OUT/(id+'-creditos.png')))
            await page.evaluate('T.A.close();T.A.home()')
        await page.evaluate("T.A.go('eu')")
        await page.locator('[data-arg=creditos]').click()
        assert await page.get_by_role('heading',name='Créditos',exact=True).count()==1
        assert await page.locator('body').evaluate('e=>e.scrollWidth<=innerWidth')
        await page.screenshot(path=str(OUT/'eu-creditos.png'))
        assert not errors,errors
        await browser.close()
    print('ok: Hanon, arpejo, blues, balanço, áudio sustentado, 2/4 e créditos')

asyncio.run(main())
