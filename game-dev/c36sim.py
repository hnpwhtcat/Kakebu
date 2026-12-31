import sys,json,asyncio
PORT=sys.argv[1];sys.argv=[sys.argv[0],PORT];sys.path.insert(0,'/home/user/kakebu/game-dev')
from m352 import boot2,async_playwright
RUN=r"""([B,seed,lv,bhp])=>{window.__s=seed;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};
 Object.assign(SAVE,{ehp:120,edmg:120,eldmg:110,elr:110,bhp:bhp,bdmg:110,potm:80});CAST0=1;PGO('grave',B,lv);G.b1=G.b1k=false;G.mt=G.pt=205;G.t=205;G.hpDone=1;FOG.T=0;FOG.I=0;
 for(let i=0;i<60;i++){G.paused=false;update(1/30)}P.x=CSL.gx;P.y=CSL.gy+600;
 const T={},H0={};let pot=0,deaths=0,st=-1,t0=G.t,hurt=0,ph=P.hp,stuck=0,lastP=[P.x,P.y],lastT=G.t,bs=[];let cb=null,cbt=0;
 for(let i=0;i<30*1500;i++){
  for(const q of (CSL?CSL.py:[]))if(q.st===4&&!T['p'+q.i])T['p'+q.i]=+(G.t-t0).toFixed(0);if(G.mt>=600&&!T.m600)T.m600=+(G.t-t0).toFixed(0);if(G.cs!==st){st=G.cs;T[st]=+(G.t-t0).toFixed(0);H0[st]=Math.round(hurt)}
  const C=CSL;let goal=null;const near=E.some(e=>!e.dead&&!e.rkW&&!(e.csPy!=null&&e.shT>0)&&Math.hypot(e.x-P.x,e.y-P.y)<150);
  if(G.cs===1&&!near){let b=null,bd=1e9;for(const e of E)if(!e.dead&&e.rk){const d=Math.hypot(e.x-P.x,e.y-P.y);if(d<bd){bd=d;b=e}}if(b)goal=[b.x,b.y]}
  if(G.cs>=3&&G.cs<5&&G.csDoor===1){goal=[C.gx,C.yT-40];if(!T.door)T.door=+(G.t-t0).toFixed(0)}else if(G.cs>=3&&G.cs<5){if(P.y>C.yB-40)goal=[C.gx,C.yB-80];else if(!near||(i%60<30)){const av=(G.mt>=330)+(G.mt>=400)+(G.mt>=470),used=C.py.filter(q=>q.st>0).length;const q=C.py.find(q=>q.st===2&&q.e&&!q.e.dead)||C.py.find(q=>q.st===1)||(used<av?C.py.find(q=>q.st===0):null);if(q)goal=[q.x,q.y+30];else if(G.csDoor===1)goal=[C.gx,C.yT-40];}}
  if(G.cs===5&&G.boss&&G.boss.seat){const a=E.find(e=>!e.dead&&e.csAn);if(a&&Math.hypot(a.x-P.x,a.y-P.y)>30)goal=[a.x,a.y+18];if(!T.king0)T.king0=+(G.t-t0).toFixed(0)}if(G.cs===5&&G.boss&&!G.boss.seat&&!T.king1)T.king1=+(G.t-t0).toFixed(0);if(G.cs===1&&G.csDuel===1&&G.csCh&&!G.csCh.dead&&Math.hypot(G.csCh.x-P.x,G.csCh.y-P.y)>40)goal=[G.csCh.x,G.csCh.y+20];if(goal){G.paused=false;G.lvQ=G.lvS=0;const dx=goal[0]-P.x,dy=goal[1]-P.y,d=Math.hypot(dx,dy);if(d>6){P.x+=dx/d*P.spd/30;P.y+=dy/d*P.spd/30;P.moving=true}update(1/30)}else PBOT(i);
  if(P.hp<ph)hurt+=ph-P.hp;if(P.hp<P.maxhp*.35){P.hp+=P.maxhp*.35;pot++}ph=P.hp;if(P.dead||G.over){P.dead=false;G.over=false;P.hp=P.maxhp;deaths++;ph=P.hp}
  const b=G.boss&&!G.boss.dead?G.boss:null;if(b&&b!==cb){cb=b;cbt=G.t}if(!b&&cb){bs.push([cb.d.name,+(G.t-cbt).toFixed(0)]);cb=null}
  if(i%90===0){if(Math.hypot(P.x-lastP[0],P.y-lastP[1])<4&&!near&&goal)stuck++;lastP=[P.x,P.y]}
  if(G.csChT&&!T.duel0)T.duel0=+(G.csChT-t0).toFixed(0);if(G.csDuel>=2&&!T.duel1)T.duel1=+(G.t-t0).toFixed(0);if(G.b2k)break}
 return JSON.stringify({T,H0,end:+(G.t-t0).toFixed(0),mt:Math.round(G.mt),cs:G.cs,lv:P.lv,pot,deaths,stuck,boss:bs,py:G.pyS,hurt:Math.round(hurt),army:Math.round(100*(DMG.army36||0)/Object.values(DMG).reduce((a,b)=>a+b,1)),armyN:SKL.filter(k=>k.cs36&&!k.dead).length,rk:G.csRk,left:E.filter(e=>!e.dead&&e.rk).length})}"""
B={'파괴':dict(flame=4,lunge=4,desecrate=4,thunder=4,boneburst=3),'지배':dict(dpull=4,roar=4,cspear=4,grasp=4,frost=4),'저주':dict(dfog=4,rmark=4,curse=4,breath=4,bspike=3)}
async def main():
    async with async_playwright() as p:
        pg=await boot2(p)
        for line in sys.argv_lines if False else LINES:
            for sd in SEEDS:
                r=await pg.evaluate(RUN,[B[line],sd,LV,BHP]);print(PORT,line,sd,r,flush=True)
        print('ERR',pg.er[:4])
import os
LINES=os.environ.get('L','지배').split(',');SEEDS=[int(x) for x in os.environ.get('S','3').split(',')];LV=int(os.environ.get('LV','17'));BHP=int(os.environ.get('BHP','200'))
asyncio.run(main())
