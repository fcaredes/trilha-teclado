"""Teste de fumaça da Trilha do Teclado: abre o app, percorre todas as lições de todos os níveis, o quiz,
o treino, o Praticar, o Eu e a prova; falha se houver erro de JS. Screenshots 390x844 em tests/out/."""
import os, sys, asyncio
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file:///' + os.path.join(ROOT, 'index.html').replace('\\', '/') + '?test'
OUT = os.path.join(ROOT, 'tests', 'out'); os.makedirs(OUT, exist_ok=True)

async def main():
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'firebase' not in m.text.lower() else None)
        await pg.goto(URL)
        shot = lambda n: pg.screenshot(path=os.path.join(OUT, n + '.png'))
        await pg.fill('#sname', 'Teste'); await pg.fill('#spin', '1234'); await pg.fill('#spin2', '1234')
        await pg.click('[data-act=setup]'); await pg.wait_for_timeout(300); await shot('01-home')
        nb = await pg.evaluate('T.BLOCKS.length')
        for lv in range(1, nb + 1):
            await pg.evaluate(f'(()=>{{T.S.block={lv};T.S.streakSeen=new Date().toISOString().slice(0,10);T.S.lv[{lv}]=T.S.lv[{lv}]||"2026-01-01"}})()')
            ids = await pg.evaluate(f'T.BLOCKS[{lv-1}].l')
            ran = False
            for id in ids:
                await pg.evaluate(f'openNode("l:{id}")')
                n = await pg.evaluate('T.UI.les.steps.length')
                for i in range(n):
                    t = await pg.evaluate('T.UI.les.steps[T.UI.les.i].t')
                    if (lv <= 2 and i < 3) or (lv > 2 and i == 0): await shot(f'l{lv}-{id}-{i}-{t}')
                    if t in ('see', 'play'):
                        big = (lv == 1 and i == 1) or (lv == 2 and id == 'maior' and t == 'play') or (lv > 2 and not ran and t == 'play')
                        if big and lv > 2: ran = True
                        await pg.evaluate('T.A.pgo()'); await pg.wait_for_timeout(4200 if big else 250)
                        if big: await shot(f'run-{id}-{i}')
                        await pg.evaluate('T.A.pstop()')
                    elif t == 'imp':
                        await pg.evaluate('T.A.pgo()'); await pg.wait_for_timeout(800); await shot(f'imp-{id}-{i}'); await pg.evaluate('playerStop()')
                    elif t == 'aula':
                        nc = await pg.evaluate('T.UI.les.steps[T.UI.les.i].cards.length')
                        for c in range(nc):
                            hq = await pg.evaluate('!!T.UI.les.steps[T.UI.les.i].cards[T.UI.les.ci].q')
                            if hq: await pg.evaluate('T.A.aans("0")')
                            await shot(f'aula-{id}-{c}')
                            if c < nc - 1: await pg.evaluate('T.A.anext()')
                    elif t == 'tap':
                        await pg.evaluate('T.A.key(String(60+T.UI.les.steps[T.UI.les.i].pc))')
                        if i == 3 and lv == 1: await shot(f'tap-{id}')
                    elif t in ('mc', 'ear'):
                        await pg.evaluate('T.A.earans("0")')
                    if await pg.evaluate('!!(T.UI.les&&!T.UI.les.done)'):
                        await pg.evaluate('nextStep()')
                await pg.evaluate('T.A.home()')
            await pg.evaluate('openNode("q")')
            for i in range(10):
                await pg.evaluate('T.A.qans("0")')
                if lv == 3 and i == 0: await shot('quiz')
                await pg.evaluate('T.A.qnext()')
            await pg.evaluate('T.A.home()')
            await pg.evaluate('openNode("d")')
            if lv == 4: await shot('treino')
            n = await pg.evaluate('T.UI.les.steps.length')
            for i in range(n):
                await pg.evaluate('nextStep()')
            await pg.evaluate('T.A.home()')
        await pg.evaluate('T.S.block=8'); await pg.evaluate('T.A.go("home")'); await shot('02-home-l8')
        await pg.evaluate('T.A.go("prac")'); await shot('03-prac')
        for k in ['esc', 'aco', 'acp', 'aq', 'imp', 'met']:
            await pg.evaluate(f'T.A.popen("{k}")'); await pg.evaluate('T.A.ptoggle()'); await pg.wait_for_timeout(700); await shot(f'03-prac-{k}'); await pg.evaluate('T.A.ptoggle()'); await pg.evaluate('T.A.pexit()')
        await pg.evaluate('T.A.go("eu")'); await shot('04-eu')
        await pg.evaluate('T.A.go("prova")'); await shot('05-prova')
        await b.close()
    if errs:
        print('ERROS:'); [print(' -', e) for e in errs[:30]]; sys.exit(1)
    print('ok: sem erro de JS')
asyncio.run(main())
