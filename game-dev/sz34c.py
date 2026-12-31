from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        r=await pg.evaluate("""()=>{PGO('ice',{thunder:1});
 const vis=(img,x,y,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.drawImage(img,x,y,w,h,0,0,w,h);const d=g.getImageData(0,0,w,h).data;let a=h,b=-1;for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(d[(j*w+i)*4+3]>60){if(j<a)a=j;if(j>b)b=j;break}return b<0?0:(b-a+1)/h};
 const o={};const im=k=>animIm(k);
 for(const k of ['cguard','rshield','gknight','iknight','leon','fsoldier','yeti']){const d=ED[k],f=ANIM[d.anim].idle[0],src=f[6]?animIm(f[6]):ASSET.anim3;const v=vis(src,f[0],f[1],f[7]||f[2],f[8]||f[3]);o[k]=+(f[3]*(d.sc||1)/AHD*v).toFixed(1)}
 const kf=kFrameBy(0,'idle0');const KI=ASSET[kf[6]]||ASSET.k[0].img;o.pk=JSON.stringify(kf).slice(0,80);
 try{o.player=+(kf[3]/AHD*vis(KI,kf[0],kf[1],kf[2],kf[3])).toFixed(1)}catch(e){o.perr=e.message}
 startDK();o.dkS=typeof dkScl==='function'?dkScl():1;const p=dkP()||'b',q=DKW[p].idle0||DKW[p][Object.keys(DKW[p])[0]];o.dkq=JSON.stringify(q);
 return JSON.stringify(o)}""")
        print(r);print('ERR',pg.er[:3])
asyncio.run(main())
