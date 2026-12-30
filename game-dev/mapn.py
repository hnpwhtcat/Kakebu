from ptestN import *
JS="""([m,mt])=>{START0=m;SAVE.dkSeen=1;go();stp(2,inv);G.hd=null;G.test=false;P.bare=false;G.arOn=false;G.mt=mt;G.pt=mt;G.hdI=9;G.riftDone=true;G.hpDone=1;G.duMet=1;if(mt>=300)G.b1=G.b1k=true;P.subs={aspd2:3,atkp:2};recalc();let a=Math.random()*6.28,s=0,s2=0,o=0,hp=0,el=0,k0=G.kills;const N=30*100;for(let i=0;i<N;i++){G.paused=false;G.lvQ=G.lvS=0;P.stunT=0;P.hp=P.maxhp;let t=null,b=1e9,n=0;for(const e of E){if(e.dead||e.spawnT>0)continue;if(onScreen(e.x,e.y,0)){n++;hp+=e.hp;if(e.d.elite||e.elite)el++}const d=Math.hypot(e.x-P.x,e.y-P.y);if(d<b){b=d;t=e}}s+=n;if(n>=15)o++;if(t&&onScreen(t.x,t.y,0)){const dx=t.x-P.x,dy=t.y-P.y;if(b>20){P.x+=dx/b*P.spd/30;P.y+=dy/b*P.spd/30}P.f=dx<0?-1:1;if(b<30&&i%10===0)for(const e of E)if(!e.dead&&Math.hypot(e.x-P.x,e.y-P.y)<34)(SRC='atk',hitE)(e,mt<120?26:mt<350?70:110,P.x,P.y,20)}else{if(i%150===0)a+=(Math.random()-.5)*1.2;P.moving=true;P.ax=Math.cos(a);P.ay=Math.sin(a);P.x+=P.ax*P.spd/30;P.y+=P.ay*P.spd/30}G.mt=mt;update(1/30);if(P.dead||G.over){P.dead=false;G.over=false}}return [s/N,o/30,G.kills-k0,hp/Math.max(1,s),el/Math.max(1,s)*100]}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for mt in(60,220,430):
            for m in('prairie','grave','ice'):
                L=[await pg.evaluate(JS,[m,mt]) for _ in range(5)];v=[sum(r[i] for r in L)/5 for i in range(5)];print(f"진행 {mt/6:.0f}% {m}: 화면 평균 {v[0]:.1f}마리, 15+ {v[1]:.0f}초/100, 처치 {v[2]:.0f}, 평균 남은 체력 {v[3]:.0f}, 정예 {v[4]:.0f}%",flush=True)
        print(pg.er[:2])
asyncio.run(main())
