import sys,json,asyncio
from m352 import boot2,async_playwright
import m352
m352.PORT=sys.argv[1]
DP=r"""([bigT,smallN])=>{PGO('prairie',{dpull:4,roar:4,cspear:4,grasp:4,frost:4});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];for(const k in PKS)delete PKS[k];state='play';
 startDK();P.dkFlt=null;P.dkT=20;const L=[];const mk=(t,dx,dy)=>{const e=spawnE(t,P.x+dx,P.y+dy);e.spawnT=0;e.hp=e.max=1e6;e.hvCd=99;L.push(e);return e};
 const big=bigT?mk(bigT,40,0):null;for(let i=0;i<smallN;i++)mk('goblin',30+i*6,(i%2?8:-8));
 const D=new Map();const oh=window.hitE;window.hitE=function(e,d,...a){if(SRC==='dpull')D.set(e,(D.get(e)||0)+d);return oh.call(this,e,d,...a)};
 P.s9cd=0;for(const k in P)if(/cd$/.test(k)&&typeof P[k]==='number'&&k!=='mcd'&&k!=='bcdm')P[k]=0;P.mp=999;useBtn('dpull',1,null);
 for(let i=0;i<40;i++){G.paused=false;update(1/30)}const pre=new Map(D);const bx0=big?[big.x,big.y]:null;let maxLift=0;P.moving=false;dpNext();
 for(let i=0;i<40;i++){G.paused=false;if(big)maxLift=Math.max(maxLift,big.lift||0);update(1/30)}window.hitE=oh;
 const thr=L.filter(e=>e!==big).map(e=>Math.round((D.get(e)||0)-(pre.get(e)||0)));
 return JSON.stringify({big:big?{type:bigT,h:Math.round(big.h),moved:Math.round(Math.hypot(big.x-bx0[0],big.y-bx0[1])),lift:Math.round(maxLift),thrDmg:Math.round((D.get(big)||0)-(pre.get(big)||0)),stun:+(big.stunT||0).toFixed(2)}:null,smallThr:thr,err:''})}"""
BK=r"""([bt,main])=>{const S=main==='c'?{dpull:4,roar:4,cspear:4,grasp:4,frost:4}:{flame:4,lunge:4,desecrate:4,thunder:4,boneburst:3};PGO(bt==='gkeeper'||bt==='fking'?'grave':bt==='bargul'||bt==='baal'?'prairie':'ice',S);G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];WARN=[];for(const k in PKS)delete PKS[k];state='play';P.maxhp=P.hp=1e7;
 const b=spawnE(bt,P.x+40,P.y);b.spawnT=0;G.boss=b;b.hp=b.max=1e8;const log=[];let br=0,tries=0,t1=null,dmgA=null,dmgB=null;
 for(let i=0;i<30*40;i++){P.swing=99;G.paused=false;G.lvQ=G.lvS=0;P.hp=1e7;b.x=P.x+40;b.y=P.y;
  const win=(b.hv&&!b.hv.hit)||(b.bwOn&&b.act&&!b.hitDone);
  if(win&&!(b.stunT>0)){tries++;const n0=G.brkN||0;P.s4cd=P.s3cd=P.s5cd=P.s6cd=0;for(const k in P)if(/cd$/.test(k)&&typeof P[k]==='number'&&k!=='mcd'&&k!=='bcdm')P[k]=0;P.mp=999;
    const h0=b.hp;(SRC='roar',hitE)(b,1000,P.x,P.y,0);const got=h0-b.hp;
    if((G.brkN||0)>n0){br++;log.push('끊음@'+G.t.toFixed(1));t1=G.t;const h1=b.hp;(SRC='atk',hitE)(b,1000,P.x,P.y,0);dmgA=Math.round(h1-b.hp);
      const lw=WARN.filter(w=>w.own===b&&w.t<w.life).length;log.push('남은예고'+lw+' 기절'+b.stunT.toFixed(1))}
    else log.push('안끊김@'+G.t.toFixed(1)+(b.brkCd>G.t?'(쿨)':''))}
  if(t1&&G.t-t1>3.2&&dmgB==null){const h1=b.hp;(SRC='atk',hitE)(b,1000,P.x,P.y,0);dmgB=Math.round(h1-b.hp);log.push('3초 뒤 피해'+dmgB+' 행동'+(b.act||'-'))}
  update(1/30)}
 let rec='';try{rec=repText('dead').split(String.fromCharCode(10)).filter(l=>/조작/.test(l)).join('')}catch(x){rec='ERR'}
 return JSON.stringify({bt,main,br,tries,dmgA,dmgB,log:log.slice(0,8),rec:rec.slice(-40)})}"""
async def main():
    async with async_playwright() as p:
        pg=await boot2(p)
        print(await pg.evaluate("()=>{const L=[];for(const [k,d] of Object.entries(ED)){if(d.boss||!ANIM[d.anim])continue;const f=ANIM[d.anim].idle[0],h=f[3]/AHD*(d.sc||1);if(h>50)L.push((d.elite?'E ':'n ')+d.name+' '+Math.round(h))}return L.join(', ')}"))
        for bt,n in (('iknight',3),('iknight',0),('tyrant',2),('golem',3)):
            print('DP',bt,n,await pg.evaluate(DP,[bt,n]),flush=True)
        for bt in ():
            print('BK',await pg.evaluate(BK,[bt,'c']),flush=True)

        print('ERR',pg.er[:3])
asyncio.run(main())
