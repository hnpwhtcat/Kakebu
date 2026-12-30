import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page()
        await pg.goto('http://localhost:8123/index.html');await pg.wait_for_function('ASSET.ready',timeout=60000)
        r=await pg.evaluate("""()=>{const o={};const t=(k,f)=>{try{o[k]=f()}catch(e){o[k]='ERR '+e.message}};
 t('ver',()=>VER);t('SK',()=>Object.fromEntries(Object.entries(SK).map(([k,v])=>[k,JSON.stringify(v).slice(0,400)])));
 t('ED',()=>Object.fromEntries(Object.entries(ED).map(([k,d])=>[k,[d.name,d.hp,d.dmg,d.sp,!!d.elite,d.boss||0,d.beh,d.anim]])));
 t('MDESC',()=>MDESC);t('BTYL',()=>JSON.stringify(BTYL).slice(0,300));t('FORGE',()=>FORGE.map(f=>[f.n,f.mx,f.u,f.i,f.lb?f.lb(f.u*f.mx):'']));t('TREE',()=>typeof TREE!=='undefined'?JSON.stringify(TREE).slice(0,600):'none');
 t('QRW',()=>QRW.map(r=>[r.i,r.n,r.d]));t('PATCHn',()=>PATCH.length);t('patchv',()=>PATCH.map(p=>p.v).slice(0,60));t('MAPN',()=>MAPN);t('BRWM',()=>JSON.stringify(BRWM));t('names',()=>Object.keys(window).length);return o}""")
        json.dump(r,open('codex/probe.json','w'),ensure_ascii=False,indent=0)
        for k,v in r.items():print('##',k,json.dumps(v,ensure_ascii=False)[:9000])
        await b.close()
asyncio.run(main())
