import asyncio,sys
from playwright.async_api import async_playwright
JS=open('/home/claude/work/t21.js').read()+'\n;'+open('/home/claude/work/t22.js').read()+'\n;START0="prairie";0'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)+' '+(e.stack or '')[:400]))
        await pg.add_init_script("if(!localStorage.getItem(window.K0='x0')){}");await pg.goto('http://localhost:8132/index.html');await pg.wait_for_function('ASSET.ready',timeout=60000)
        await pg.evaluate("()=>{SAVE.name='x';SAVE.seenVer=PATCH[0].v;SAVE.sfx=false;SAVE.bgm=false;window.requestAnimationFrame=()=>0}")
        await pg.evaluate(JS)
        for name in sys.argv[1:]:
            
            try:
                r=await pg.evaluate(f"()=>T_{name}()");print(name,r,flush=True)
            except Exception as ex:print(name,"EXC",str(ex)[:500],flush=True)
            await pg.evaluate("()=>{if(G)render();try{updHUD()}catch(e){}}")
            await pg.screenshot(path=f'/tmp/w_{name}.png')
        print('ERR',errs[:6])
asyncio.run(main())
