import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1)
        er=[];pg.on('pageerror',lambda e:er.append(str(e)));await pg.goto('file:///home/claude/work/codex/pub/index.html')
        print(await pg.evaluate("[document.documentElement.scrollWidth,innerWidth,[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src.slice(-20))]"))
        for id in ['flow','event','skill','mon','boss','ally','forge','next']:
            await pg.evaluate(f"document.getElementById('{id}').scrollIntoView()");await pg.wait_for_timeout(250);await pg.screenshot(path=f'/tmp/c_{id}.png')
        for f in ['prairie','grave','ice','cow','min','event']:
            await pg.click(f'.chips button[data-f="{f}"]');print(f,await pg.evaluate("[...document.querySelectorAll('.mo')].filter(c=>!c.hidden).length"))
        await pg.fill('#sq','산사태');print('search',await pg.evaluate("[...document.querySelectorAll('.sk')].filter(c=>!c.hidden).length"));print(er);await b.close()
asyncio.run(main())
