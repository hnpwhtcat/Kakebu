import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page()
        await pg.goto('http://localhost:8123/index.html');await pg.wait_for_function('ASSET.ready',timeout=60000)
        r=await pg.evaluate("""()=>({ver:VER,SK:Object.keys(SK).map(k=>({id:k,t:SK[k].t,off:!!SK[k].off,n:SK[k].n,d:SK[k].d,i:SK[k].i,a:skD(k,1),b:skD(k,5)})),
 ED:Object.fromEntries(Object.entries(ED).map(([k,d])=>[k,{n:d.name,hp:d.hp,dm:d.dmg,sp:d.sp,el:!!d.elite,b:d.boss||0,h:!!d.herald,bt:!!d.bounty,f:ANIM[d.anim].idle[0]}])),
 MDESC,BTYL,WV:{prairie:WAVES,grave:GWAVES,ice:IWAVES},TREE,PATCH,QRW:QRW.map(r=>[r.i,r.n,r.d]),
 FORGE:FORGE.map(f=>[f.i,f.n,f.mx,f.u,f.lb?f.lb(f.u*f.mx):'']),W:[1,4,7,10].map(n=>[n,WPC(n),WPA(n),WPB(n),WPG(n)]),
 C:Object.fromEntries(Object.keys(CMPT).map(k=>[k,ANIM[k]?ANIM[k].idle[0]:null])),pika:ANIM.pika.idle[0],pikaS:ANIM.pikaS.idle[0],wk:WKS2,ico:getComputedStyle((()=>{const e=document.createElement('i');e.className='ico';document.body.appendChild(e);return e})()).backgroundImage.slice(0,90)+' '+(()=>{const e=document.querySelector('i.ico');const c=getComputedStyle(e);return c.backgroundSize+' '+c.width})()})""")
        json.dump(r,open('codex/data.json','w'),ensure_ascii=False);print(r['ver'],len(r['SK']),r['ico'],[k for k,v in r['C'].items() if not v],r['FORGE'][:3],r['W'])
        await b.close()
asyncio.run(main())
