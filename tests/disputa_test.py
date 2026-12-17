"""Placar misto e legado, mascotes locais, empates e controles em tamanho de celular."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'tests/out/disputa'

FIXTURE="""()=>{
 T.S.name='Rafael';T.S.pin='1234';T.S.grp={id:'TESTE',own:true};
 T.UI.les=null;T.UI.view='disputa';T.UI.dsort='xpw';
 const base=Object.assign(myStats(),{minw:25,mint:12,goal:20,st:3,lv:2,req:0,upd:Date.now()}),
 list=[
  Object.assign({},base,{uid:'me',name:'Rafael',inst:'teclado',xpw:200,xp:400}),
  Object.assign({},base,{uid:'g',name:'João',inst:'guitarra',xpw:200,xp:350}),
  Object.assign({},base,{uid:'b',name:'Beatriz',inst:'bateria',xpw:150,xp:300,req:2}),
  Object.assign({},base,{uid:'old',name:'Nome comprido de um participante antigo',xpw:20,xp:100})
 ];delete list[3].inst;
 T.UI.dsp={first:0,data:{id:'TESTE',me:'me',list,ap:{},at:Date.now()}};render();
}"""

async def main():
    OUT.mkdir(parents=True,exist_ok=True)
    errors=[];remote=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch()
        page=await browser.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        page.on('pageerror',lambda e:errors.append(str(e)))
        async def block_remote(route):
            remote.append(route.request.url)
            await route.abort()
        await page.route('**/*firestore*',block_remote)
        await page.goto((ROOT/'index.html').as_uri()+'?test')
        await page.evaluate('document.fonts.ready')
        await page.evaluate(FIXTURE)
        await page.wait_for_function("[...document.querySelectorAll('.rkpet')].every(i=>i.complete&&i.naturalWidth>0)")
        assert await page.locator('.rkpet').evaluate_all('es=>es.map(e=>e.alt)')==['Teclado','Guitarra','Bateria','Guitarra']
        assert await page.locator('.rkpet').evaluate_all('es=>new Set(es.map(e=>e.src)).size')==3
        assert await page.locator('.inst').count()==0
        assert await page.locator('.rk.lead').count()==2
        assert await page.locator('.rkv').evaluate_all("es=>es.map(e=>e.firstChild.textContent)")==['200','200','150','20']
        assert await page.locator('[data-act=gapr][data-arg=b]').count()==1
        assert await page.locator('.rk').evaluate_all("es=>es.every(r=>r.querySelector('.rkpet').getBoundingClientRect().right<=r.querySelector('.rnm').getBoundingClientRect().left)")
        assert await page.evaluate("dRow({inst:'teclado'}).inst==='teclado'&&dRow({inst:'bateria'}).inst==='bateria'&&dRow({}).inst==='guitarra'&&dRow({inst:'desconhecido'}).inst==='guitarra'")
        assert await page.evaluate("(()=>{const x=dRow({wk:'2000-01-01',xpw:99,minw:33,xp:400,upd:0,mint:20});return x.xpw===0&&x.minw===0&&x.today===0&&x.xp===400})()")
        await page.screenshot(path=str(OUT/'misto-390.png'))
        await page.locator('[data-act=dsort][data-arg=xp]').click()
        assert await page.locator('.rkv').evaluate_all("es=>es.map(e=>e.firstChild.textContent)")==['400','350','300','100']
        await page.screenshot(path=str(OUT/'xp-total-390.png'))
        await page.evaluate("T.UI.dsp.data.list.forEach(x=>x.inst='teclado');render()")
        assert await page.locator('.rkpet[alt=Teclado]').count()==4
        await page.screenshot(path=str(OUT/'mesmo-instrumento-390.png'))
        await page.set_viewport_size({'width':320,'height':720})
        await page.evaluate(FIXTURE)
        assert await page.locator('body').evaluate('e=>e.scrollWidth<=innerWidth')
        assert await page.locator('.rkv').evaluate_all('es=>es.every(e=>e.getBoundingClientRect().right<=innerWidth)')
        await page.screenshot(path=str(OUT/'misto-320.png'))
        await page.set_viewport_size({'width':390,'height':844})
        await page.evaluate("T.UI.dsp.data.list=[];render()")
        assert await page.locator('.rkpet').count()==0
        await page.screenshot(path=str(OUT/'vazio-390.png'))
        await page.evaluate("T.UI.dsp.err='Sem internet: mostrando o último placar.';render()")
        await page.screenshot(path=str(OUT/'offline-390.png'))
        assert not errors,errors
        assert not remote,remote
        await browser.close()
    print('ok: três mascotes, teclado, legado, empates, XP, aprovação e larguras 320/390')

asyncio.run(main())
