import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width':390,'height':844}, device_scale_factor=2)
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.goto('http://127.0.0.1:8765/index.html'); await pg.wait_for_timeout(500)
        cards = await pg.locator('.card').count(); rows = await pg.locator('.card .row').count()
        print('cards',cards,'rows',rows,'prog',await pg.inner_text('#prog'))
        # rate first two candidates of card 1
        btns = pg.locator('.card').first.locator('.row').nth(1).locator('button')
        print('btn texts', await btns.all_inner_texts())
        await btns.nth(1).click(); await pg.wait_for_timeout(200)
        await pg.locator('.card').first.locator('.row').nth(2).locator('button').nth(3).click(); await pg.wait_for_timeout(200)
        print('prog after', await pg.inner_text('#prog'))
        print('meta', await pg.locator('.card').first.locator('.meta').all_inner_texts())
        # audio loadable? check a candidate file fetch + play
        ok = await pg.evaluate("""async()=>{const u=DATA.cands[0].url;const r=await fetch(u);const a=new Audio(u);await new Promise(res=>{a.oncanplaythrough=res;a.onerror=res;a.load()});return [r.status,r.headers.get('content-type'),a.duration]}""")
        print('audio check', ok)
        await pg.click('#reveal'); await pg.wait_for_timeout(200)
        print('summary', (await pg.inner_text('#sum'))[:400].replace('\n',' | '))
        # azure button without network -> graceful
        await pg.locator('.card').first.locator('button.ref').click(); await pg.wait_for_timeout(1500)
        print('azure btn', await pg.locator('.card').first.locator('button.ref').inner_text())
        await pg.screenshot(path='/tmp/page_top.png'); 
        await pg.evaluate("window.scrollTo(0,700)"); await pg.screenshot(path='/tmp/page_mid.png')
        print('errors', errs)
        await b.close()
asyncio.run(main())
