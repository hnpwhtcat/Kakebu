from ptestN import *
import base64,json
JS=r"""()=>{PGO('prairie',{thunder:1});const keys=['iknight','gguard','sKnight','mking','yeti','ibrute','fhero','fsoldier','fassn','bloat','hDrum','cguard','rshield','yetiN','fmage','iblade','mFrost','mImp','mDig','mSquire','mPriest','mXbow','mWraith','mIce','mWisp','mArcher','gknight'];
 const mk=(w,h,fn)=>{const c=document.createElement('canvas');c.width=Math.ceil(w*HD);c.height=Math.ceil(h*HD);const g=c.getContext('2d');g.imageSmoothingEnabled=false;g.setTransform(HD,0,0,HD,0,0);const o=lc;lc=g;try{fn(g)}finally{lc=o}return c};
 const cells=[];const kf=kFrameBy(0,'idle0'),KI=ASSET.k[0].img;cells.push({k:'player',n:'주인공',c:mk(kf[2]/AHD+4,kf[3]/AHD+4,g=>g.drawImage(KI,kf[0],kf[1],kf[2],kf[3],2,2,kf[2]/AHD,kf[3]/AHD)),src:kf[3]});
 const low=[];for(const k of keys){const d=ED[k],fr=ANIM[d.anim].idle[0],sc=d.sc||1,w=fr[2]*sc/AHD,h=fr[3]*sc/AHD;cells.push({k,n:d.name,c:mk(w+4,h+4,g=>drawAnim(ASSET.anim,fr,2+fr[4]*sc/AHD,2+fr[5]*sc/AHD,1,sc,0)),src:fr[8]||0,tag:(d.boss?'보스':d.elite?'정예':'')});if(!fr[8]||fr[8]<60)low.push(k+'('+(fr[8]||('없음 '+fr[3]))+')')}
 const S=2,W=1400,pad=8,lab=30,out=[];let per=Math.ceil(cells.length/2);
 for(let p=0;p<2;p++){const L=cells.slice(p*per,(p+1)*per);if(!L.length)break;let x=pad,y=pad,rh=0;const pos=[];for(const q of L){const cw=Math.max(q.c.width*S,110),ch=q.c.height*S+lab;if(x+cw>W-pad){x=pad;y+=rh+pad;rh=0}pos.push([x,y,cw,ch]);x+=cw+pad;rh=Math.max(rh,ch)}
  const C=document.createElement('canvas');C.width=W;C.height=y+rh+pad;const g=C.getContext('2d');g.fillStyle='#7f7f7f';g.fillRect(0,0,W,C.height);g.imageSmoothingEnabled=false;g.textAlign='center';
  L.forEach((q,i)=>{const [x,y,cw,ch]=pos[i];g.fillStyle='#737373';g.fillRect(x,y,cw,ch);g.drawImage(q.c,x+(cw-q.c.width*S)/2,y+ch-lab-q.c.height*S,q.c.width*S,q.c.height*S);g.fillStyle=q.src&&q.src<60||!q.src&&q.k!=='player'?'#ffd0d0':'#fff';g.font='bold 13px sans-serif';g.fillText(q.n+(q.tag?' ('+q.tag+')':''),x+cw/2,y+ch-16);g.font='11px monospace';g.fillStyle='#e8e8e8';g.fillText(q.k+' · '+(q.src||'?')+'px',x+cw/2,y+ch-3)});out.push(C.toDataURL('image/png'))}
 return JSON.stringify({out,low,n:cells.length})}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p);r=json.loads(await pg.evaluate(JS))
        for i,u in enumerate(r['out']):open(f'/mnt/project-files/v1235/remake_roster_{i+1}.png','wb').write(base64.b64decode(u.split(',')[1]))
        print(r['n'],len(r['out']));print('LOW',' '.join(r['low']));print('ERR',pg.er[:3])
asyncio.run(main())
