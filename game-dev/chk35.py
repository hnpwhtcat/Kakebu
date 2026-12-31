from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{const bad=[];let n=0;for(const k in ANIM){const A=ANIM[k];for(const r in A){const L=A[r];if(!Array.isArray(L))continue;for(const f of L){if(!Array.isArray(f)||f[6]<20)continue;n++;const im=animIm(f[6]);if(!im||f[0]+f[7]>im.width||f[1]+f[8]>im.height)bad.push(k+'.'+r)}}}
 for(const k in STM){const m=STM[k];if(m[6]&&(m[0]+m[2]>ASSET.struct.width||m[1]+m[3]>ASSET.struct.height))bad.push('STM '+k)}
 for(const k in Q35){const q=Q35[k];if(q[0]+q[2]>ASSET.q35.width||q[1]+q[3]>ASSET.q35.height)bad.push('Q '+k)}
 const miss=['iknight','gguard','mFrost','mking','fsoldier','fassn','bloat','fhero','hDrum','mImp','mDig','mSquire','mPriest','mXbow','mWraith','mIce','mWisp','mArcher','sKnight','yeti','yetiN','fmage','iblade','ibrute','cguard','rshield'].filter(k=>!ANIM[k]||ANIM[k].idle[0][6]<20);
 return JSON.stringify({n,bad:bad.slice(0,20),miss,sk:Object.keys(ANIM.sKnight),fh:ANIM.fhero.pr.map(f=>f[6])})}"""))
        print('ERR',pg.er[:3])
asyncio.run(main())
