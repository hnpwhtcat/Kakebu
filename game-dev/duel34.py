from ptestN import *
JS="""([m,k,lv,pw,avoid])=>{PGO(m,{dpull:4,lunge:3,thunder:2,maw:2,aspd2:5,atkp:5,armr:3,hpp:3,critd:5});P.main='x';G.mt=400;P.lv=25;G.hpDone=true;recalc();P.pa*=pw;E.length=0;for(const q in PKS)delete PKS[q];startDK();P.dkFlt=null;G.duMet=1;duPlace(false,k);DU.lv=lv;DU.x=P.x+50;DU.y=P.y;let t0=null,tb=null,dmg=0,big=0,n=0;const oh=hurtP;window.hurtP=function(d,f,q){const h=P.hp,r=oh(d,f,q),v=h-P.hp;if(v>0){dmg+=v;n++;big=Math.max(big,v)}return r};let i=0,res='시간초과';for(;i<30*90;i++){P.dkT=20;P.maxhp=180;P.hp=180;G.paused=false;G.lvQ=G.lvS=0;for(const e of E)if(!e.d.duel&&!e.dead)e.dead=true;
 if(DU&&DU.st==='on'){if(tb==null)tb=i/30;const b=DU.e,dx=b.x-P.x,dy=b.y-P.y,d=Math.hypot(dx,dy)||1;let vx=0,vy=0;if(d>26){vx=dx/d;vy=dy/d}if(avoid){for(const w of WARN){const ox=P.x-w.x,oy=(P.y+8-w.y)/.6,q=Math.hypot(ox,oy)||1;if(w.k==='c'&&q<w.r*1.15+8){vx=ox/q;vy=oy/q}else if(w.k==='cone'||w.k==='l'){vx=-Math.sin(w.a);vy=Math.cos(w.a)}}if(b.st!=='move'&&b.st!=='bow'&&b.at<.7&&d<70&&!WARN.length){vx=-dy/d;vy=dx/d}}P.x+=vx*P.spd/30;P.y+=vy*P.spd/30;P.f=dx<0?-1:1}
 update(1/30);if(tb!=null&&(!DU||DU.st!=='on')){res=DU?DU.st:'없음';break}}window.hurtP=oh;const T=i/30-tb;return `${res} 시작 ${tb&&tb.toFixed(1)}초 싸움 ${T.toFixed(1)}초 초당피해 ${(dmg/T).toFixed(1)} 큰한방 ${Math.round(big)} (${n}회)`}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for m,k in (('prairie','swordm'),('grave','hknight'),('ice','lancer')):
            for lv in (0,2):
                for a in (0,1): print(k,'단계',lv,'피하기' if a else '붙어있기',await pg.evaluate(JS,[m,k,lv,1,a]),flush=True)
            print(k,'화력 4배',await pg.evaluate(JS,[m,k,0,4,0]),flush=True)
        print(pg.er[:2])
asyncio.run(main())
