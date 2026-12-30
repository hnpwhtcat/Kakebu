import sys
if sys.argv[1]!='old':from ptestN import *
else:from ptestL import *
JS=r"""([m,late,sys_nn])=>{START0=m;SAVE.dkSeen=1;go();stp(2,inv);G.hd=null;G.test=false;if(late){G.mt=310;G.pt=310;G.hdI=9;G.b1=G.b1k=true;G.riftDone=true;G.hpDone=1;G.duMet=1}P.bare=false;G.arOn=false;recalc();let H=P.maxhp;let deaths=0,hpv=H;const DMGQ=late?90:26;
let a=Math.random()*6.28,none=0,lon=0,cur=0,dt0=0,crowd=0,pk=0,over=0,worst=0,win=[];const mt0=G.mt,k0=G.kills,x0=P.lv;const K={f:0,i:0};
for(let i=0;i<4500;i++){for(const e of E)if(!e._oq){e._oq=1;e._pk0=!!(e.pk||e.camp)}const live=E.slice();G.paused=false;G.lvQ=G.lvS=0;P.stunT=0;if(sys_nn)G.cbT=-9;H=P.maxhp;const h=P.hp=H;P.pot=0;let t=null,b=1e9,n=0;for(const e of E){if(e.dead||e.spawnT>0)continue;if(onScreen(e.x,e.y,0)&&!e.cIdle&&!(e.pk&&PKS[e.pk]&&PKS[e.pk].idle))n++;const d=Math.hypot(e.x-P.x,e.y-P.y);if(d<b){b=d;t=e}}crowd+=n;pk=Math.max(pk,n);if(n>=15)over++;
if(t&&onScreen(t.x,t.y,0)){cur=0;const dx=t.x-P.x,dy=t.y-P.y;if(b>20){P.moving=true;P.ax=dx/b;P.ay=dy/b;P.x+=dx/b*P.spd/30;P.y+=dy/b*P.spd/30}else P.moving=false;P.f=dx<0?-1:1;P.aimD=Math.atan2(dy,dx);if(b<26&&i%12===0&&P.atkT>.3)for(const e of E)if(!e.dead&&Math.hypot(e.x-P.x,e.y-P.y)<32)(SRC='atk',hitE)(e,DMGQ,P.x,P.y,20)}
else{cur+=1/30;lon=Math.max(lon,cur);none+=1/30;if(i%150===0)a+=(Math.random()-.5)*1.2;P.moving=true;P.ax=Math.cos(a);P.ay=Math.sin(a);P.x+=P.ax*P.spd/30;P.y+=P.ay*P.spd/30}
update(1/30);let ls=Math.max(0,h-P.hp)/H*100;if(P.dead||G.over){P.dead=false;G.over=false;ls=100}hpv=Math.min(100,hpv+0);dt0+=ls;win.push(ls);if(win.length>300)win.shift();if(i%30===0)worst=Math.max(worst,win.reduce((q,v)=>q+v,0));for(const e of live)if(e.dead&&!e._cq&&!e.gone&&!e.illu&&!e.minion){e._cq=1;K[e._pk0?'f':'i']++}}
return {f:K.f,i:K.i,og:(G.ogF||0)+':'+(G.ogI||0),none:Math.round(none),lon:+lon.toFixed(1),kills:G.kills-k0,dmg:Math.round(dt0),worst10:Math.round(worst),avgN:+(crowd/4500).toFixed(1),maxN:pk,over15s:Math.round(over/30),amb:G.ambN||0,lv:P.lv-x0,mt:Math.round((G.mt-mt0)/6),d20:win.length}}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for late in (0,1):
            for m in ('prairie','grave','ice'):
                R=[await pg.evaluate(JS,[m,late,1 if sys.argv[1]=='nonoise' else 0]) for _ in range(4)]
                print(sys.argv[1],'MID' if late else 'EARLY',m,{k:(round(sum(r[k] for r in R)/4,1) if k!='og' else ' '.join(r[k] for r in R)) for k in R[0]},'lonmax',max(r['lon'] for r in R),flush=True)
        print('ERR',pg.er[:3])
asyncio.run(main())
