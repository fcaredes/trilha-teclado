"""Entrada real da interface com módulos Firebase simulados, sem acessar grupos reais."""
import asyncio,hashlib,json
from pathlib import Path
from playwright.async_api import async_playwright

ROOT=Path(__file__).resolve().parents[1]
URL=(ROOT/'index.html').as_uri()+'?test'
OUT=ROOT/'tests/out/entrada'
PIN='2468'
PH={'s':'sal-de-teste','h':hashlib.sha256(('sal-de-teste:'+PIN).encode()).hexdigest()}

MODULES={
 'firebase-app.js':'export const initializeApp=()=>({});',
 'firebase-auth.js':"""export const getAuth=()=>({});
 export function onAuthStateChanged(auth,cb){queueMicrotask(()=>cb({uid:window.fixture.uid}));return()=>{}}
 export const signInAnonymously=async()=>({user:{uid:window.fixture.uid}});""",
 'firebase-firestore-lite.js':"""
 export const getFirestore=()=>({});
 export const doc=(db,...path)=>({path:path.join('/')});
 export const collection=doc;
 export async function getDoc(ref){const x=window.fixture.docs[ref.path];return{exists:()=>!!x,data:()=>x}}
 export async function setDoc(ref,data){window.fixture.docs[ref.path]=structuredClone(data)}
 export async function updateDoc(ref,data){Object.assign(window.fixture.docs[ref.path],structuredClone(data))}
 export async function deleteDoc(ref){delete window.fixture.docs[ref.path]}
 export async function getDocs(ref){return{forEach:fn=>Object.entries(window.fixture.docs).filter(([key])=>key.startsWith(ref.path+'/')&&key.split('/').length===ref.path.split('/').length+1).forEach(([key,x])=>fn({id:key.split('/').at(-1),data:()=>x}))}}
 """
}

async def main():
    OUT.mkdir(parents=True,exist_ok=True)
    errors=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch()
        for own,previous in [(True,''),(False,''),(True,'1357'),(False,'1357')]:
            context=await browser.new_context(viewport={'width':390,'height':844},device_scale_factor=2)
            fixture={'uid':'owner' if own else 'member','docs':{'g/TESTE1':{'own':'owner','ph':PH,'out':[]}}}
            await context.add_init_script('window.fixture='+json.dumps(fixture))
            async def sdk(route):
                name=route.request.url.rsplit('/',1)[-1]
                assert name in MODULES,name
                await route.fulfill(body=MODULES[name],content_type='application/javascript',headers={'Access-Control-Allow-Origin':'*'})
            await context.route('**/firebasejs/**',sdk)
            page=await context.new_page()
            page.on('pageerror',lambda e:errors.append(str(e)))
            await page.goto(URL)
            if previous:
                await page.evaluate("pin=>{T.S.pin=pin;T.S.name='Nome anterior';T.S.xp=[{n:37,w:'Antes',d:'2026-12-01'}];T.UI.view='eu';render()}",previous)
            await page.locator('[data-act=hascode]').click()
            await page.fill('#jcode','TESTE1')
            await page.locator('[data-act=codeok]').click()
            await page.fill('#jname','Rafael')
            await page.locator('[data-act=join]').click()
            await page.wait_for_function('T.UI.inv===null')
            state=await page.evaluate('({pin:T.S.pin,ph:T.S.pinH,grp:T.S.grp})')
            assert await page.locator('#sname').count()==0,('voltou ao cadastro',own,previous,state)
            assert await page.get_by_role('heading',name='Disputa',exact=True).count()==1
            assert state['grp']=={'id':'TESTE1','own':int(own)}
            assert state['ph']==PH
            if previous:assert await page.evaluate('T.S.xp[0].n===37')
            await page.screenshot(path=str(OUT/f'entrada-{own}-{bool(previous)}.png'))
            await page.goto(URL)
            assert await page.locator('#sname').count()==0
            assert await page.evaluate('T.S.grp.id')=='TESTE1'
            await page.evaluate("T.A.go('pais')")
            await page.locator('[data-act=unlockpais]').click()
            for wrong in [previous or '#','0000']:
                await page.fill('#pinx',wrong)
                await page.evaluate('T.A.pinok()')
                assert 'errada' in await page.locator('#perr').inner_text()
            await page.fill('#pinx',PIN)
            await page.locator('[data-act=pinok]').click()
            await page.wait_for_selector('#pname')
            await page.screenshot(path=str(OUT/f'coordenador-{own}-{bool(previous)}.png'))
            await page.evaluate('T.grpLeave()')
            if previous:
                assert await page.evaluate('T.S.pin')==previous
                assert await page.evaluate('T.S.pinH') is None
            elif own:
                await page.evaluate('render();T.A.gcreate()')
                await page.wait_for_function('!!T.S.grp')
                assert await page.evaluate('fixture.docs["g/"+T.S.grp.id].ph')==PH
            await context.close()
        assert not errors,errors
        await browser.close()
    print('ok: criador e convidado, instalação nova e progresso anterior, senha protegida e recarga')

asyncio.run(main())
