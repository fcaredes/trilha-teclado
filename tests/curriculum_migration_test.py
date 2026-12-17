"""Migração idempotente da ordem, acesso anterior e aplicação em cada aula."""
import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).resolve().parents[1]
MAP={11:12,12:13,13:14,14:15,15:11}
URL=(ROOT/'index.html').as_uri()+'?test'
OUT=ROOT/'tests/out/didatica'

async def main():
    OUT.mkdir(parents=True,exist_ok=True)
    errors=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch()
        for block in [1,10,11,12,13,14,15,16,20,21]:
            page=await browser.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
            page.on('pageerror',lambda e:errors.append(str(e)))
            await page.goto(URL)
            old={'v':1,'name':'Teste','pin':'1234','block':block,
                 'xp':[{'n':231,'w':'Antes da mudança','d':'2026-11-01'}],
                 'les':{'notas':1,'vg5':1,'iiFa':1},'quiz':{str(i):80+i%3 for i in range(1,21)},
                 'lv':{str(i):f'2026-11-{i:02}' for i in range(1,min(block+1,22))},
                 'prizes':{**{str(i):f'Prêmio {i}' for i in range(1,21)},'week':'Jantar'},
                 'sess':{'2026-11-11':'short','2026-11-12':'full'},
                 'treino':{'2026-11-11':1},'play':{'2026-11-11':360},
                 'log':[{'b':11,'d':'2026-11-12'}],'req':block,'view':'score'}
            await page.evaluate("s=>localStorage.setItem('trilha-teclado-v1',JSON.stringify(s))",old)
            await page.reload()
            now=await page.evaluate('T.S')
            completed={MAP.get(i,i) for i in range(1,min(block,21))}
            expected=next((i for i in range(1,21) if i not in completed),21)
            assert now['curriculum']==2 and now['block']==expected,(block,now['block'])
            for key in ['xp','les','sess','treino','play','view']:assert now[key]==old[key],(block,key)
            for i in range(1,21):
                new=str(MAP.get(i,i))
                assert now['prizes'][new]==f'Prêmio {i}'
                assert now['quiz'][new]==old['quiz'][str(i)]
                if i<block:assert now['approved'][new]
                if i<=block:assert now['openLevels'][new]
            assert now['prizes']['week']=='Jantar'
            assert now['curriculumArchive']['req']==block and now['req']==0
            assert now['log'][0]['b']==12
            await page.reload()
            again=await page.evaluate('T.S')
            for key in ['block','approved','openLevels','levelHistory','prizes','quiz','xp','curriculumArchive']:
                assert again[key]==now[key],(block,key,'segunda carga')
            if block in [11,15,21]:await page.screenshot(path=str(OUT/f'migracao-antigo-{block}.png'))
            await page.close()
        page=await browser.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
        page.on('pageerror',lambda e:errors.append(str(e)))
        await page.goto(URL)
        await page.evaluate("()=>{T.S.pin='1234';T.S.block=20}")
        titles=await page.evaluate('T.BLOCKS.map(b=>b.t)')
        assert titles[10]=='Harmonia funcional' and ('5 notas' in titles[11] or 'Neo soul' in titles[11]) and titles[12]=='II–V–I'
        ids=await page.evaluate('T.BLOCKS.slice(10).flatMap(b=>b.l)')
        for id in ids:
            await page.evaluate("id=>openNode('l:'+id)",id)
            cards=await page.evaluate('T.UI.les.steps[0].cards')
            assert any(c.get('mk') and c.get('snd') for c in cards),id
            assert any(c.get('mk') and c.get('q',{}).get('q','').startswith('Você vai começar') for c in cards),id
            assert not any('voicing' in c.get('m','').lower() or 'Five Note' in c.get('m','') or 'upper structure' in c.get('m','') for c in cards),id
            if id in ['vg5','sextaDim','formaImp']:
                await page.screenshot(path=str(OUT/(id+'-inicio.png')))
                ci=next(i for i,c in enumerate(cards) if c.get('q',{}).get('q','').startswith('Você vai começar'))
                await page.evaluate("i=>{T.UI.les.ci=i;render()}",ci)
                await page.screenshot(path=str(OUT/(id+'-aplicacao.png')))
            if id=='sextaDim':
                assert set(cards[0]['mk'])=={'60','64','67','69','72'}
                assert all(n['h']=='p' for c in cards if 'mk' in c for n in c['mk'].values())
        assert not errors,errors
        await browser.close()
    print('ok: 10 estados antigos, migração idempotente, prêmios e aplicação em todas as aulas avançadas')

asyncio.run(main())
