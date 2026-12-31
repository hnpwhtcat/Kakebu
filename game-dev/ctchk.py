from ptestN import *
import re
src=open('/home/claude/t32/index.html').read()
def block(beh):
    m=re.search(r"\n\s*case '%s':\{"%re.escape(beh),src)
    if not m:return None
    i=m.end();n=re.search(r"\n\s*case '[\w]+':\{",src[i:]);return src[i:i+(n.start() if n else 3000)]
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        L=await pg.evaluate("()=>JSON.stringify(Object.values(ED).filter(d=>(d.elite||['orc','goblin','gShaman','bshield','gknight','archer','cguard','fmage','orcar'].includes(d.id))&&!d.boss&&!d.hero&&!d.duel).map(d=>[d.id,d.name,d.beh,d.dmg,!!d.hvw,!!d.elite]))")
        import json
        for k,n,b,dm,hv,el in json.loads(L):
            B=block(b);att='?' if B is None else ('yes' if re.search(r"hurtP|eShoot|EB\.push|HZ\.push|pHit|knockP",B) else 'NO')
            if att!='yes':print(k,n,b,dm,'hvw' if hv else '','elite' if el else 'normal',att)
        print('ERR',pg.er[:2])
asyncio.run(main())
