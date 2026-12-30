import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page()
        await pg.goto('http://localhost:8123/index.html');await pg.wait_for_function('ASSET.ready',timeout=60000)
        print(json.dumps(await pg.evaluate("""()=>{const o={};const t=(k,f)=>{try{o[k]=f()}catch(e){o[k]='ERR '+e.message}};
 t('goblin',()=>[MDESC.goblin,MDESC.ghoul,MDESC.archer,MDESC.farmer,MDESC.kcow,MDESC.lcow,MDESC.kking]);t('nodesc',()=>Object.keys(ED).filter(k=>!MDESC[k]));
 t('traits',()=>TRAITS);t('compS',()=>Object.keys(ANIM).filter(k=>/^c[A-Z]/.test(k)));t('TGM',()=>typeof TGM);t('nskills',()=>Object.values(SK).filter(x=>!x.off).length);
 t('skd',()=>Object.keys(SK).map(k=>[k,SK[k].t,!!SK[k].off,skD(k,1),skD(k,5)]));t('xp',()=>[1,2,3,4,5,10,15,20].map(l=>xpNeed(l)));return o}"""),ensure_ascii=False)[:9000])
        await b.close()
asyncio.run(main())
