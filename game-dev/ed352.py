from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{const o=[];for(const t of ['archer','fmage','orcar','iarch','fassn','yeti','yetiN','fhero','lich','queen','bargul','elder','rmar','mXbow','mArcher','mPriest','mFrost','cArcher']){const d=ED[t];if(!d){o.push(t+':none');continue}o.push(t+':'+JSON.stringify({n:d.name,ai:d.ai,ms:d.ms,b:d.boss,el:d.elite,h:d.hero,mi:d.minion,sz:d.sz||d.size}))}return o.join('\\n')}"""))
        print(await pg.evaluate("""()=>{const L=[];for(const [k,d] of Object.entries(ED)){if(d.ms||['archer','fmage','iarch','assn','yeti','rmar'].includes(d.ai))L.push(k+'/'+d.ai+'/'+(d.ms||'')+'/'+(d.boss?'B':'')+(d.elite?'E':'')+(d.minion?'M':''))}return L.join(' ')}"""))
        print(await pg.evaluate("()=>{PGO('ice',{});const e=spawnE('archer',P.x+50,P.y);return [P.y,e.y,e.h,P.h||'',typeof drawE].join(',')}"))
asyncio.run(main())
