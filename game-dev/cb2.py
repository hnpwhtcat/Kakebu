from ptestN import *
JS="""([m,main,B,V])=>{window._cu=window._cu||crsUpd.toString();let s=_cu;for(const [a,b] of V){if(!s.includes(a))return 'NO '+a;s=s.replaceAll(a,b)}window.crsUpd=(0,eval)('('+s+')');PGO(m,B);P.main=main;G.mt=430;recalc();startDK();G.hpDone=true;let cb=0,tot=0;const oh=hitE;window.hitE=function(e,d,...r){const h=e.hp,s=SRC,q=oh(e,d,...r);const v=Math.max(0,h-Math.max(0,e.hp));tot+=v;if(s==='cburst')cb+=v;return q};const k0=G.kills;for(let i=0;i<30*90;i++){P.dkT=20;P.hp=P.maxhp;P.mp=P.mpMax;PBOT(i+9)}window.hitE=oh;return [G.cxN||0,Math.round(tot/90),Math.round(cb/tot*100),G.kills-k0]}"""
C=dict(breath=5,curse=5,rmark=3,bspike=2,devour=5,dfog=1,maw=2,thunder=2,lunge=4,dpull=3,aspd2=5,atkp=3,landslide=3)
D=dict(dpull=5,roar=3,grasp=4,cspear=3,frost=3,maw=3,aspd2=5,atkp=3,landslide=3,lunge=3)
F=dict(flame=5,lunge=4,thunder=4,boneburst=3,grulok=3,maw=2,roar=2,aspd2=5,atkp=3,landslide=3)
A=("x4?2:1,2","1,2");R1=("x4?1.5:1","x4?1.25:1");H=(":.3))",":.2))")
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        async def go(nm,mm,b,V):
            for m in('prairie','grave','ice'):
                L=[]
                for _ in range(4):L.append(await pg.evaluate(JS,[m,mm,b,V]))
                if isinstance(L[0],str):print(L[0]);return
                print(nm,m,'폭발/분 %d DPS %d 폭발비중 %d%% 처치/분 %d'%tuple([sum(r[0] for r in L)/6,sum(r[1] for r in L)/4,sum(r[2] for r in L)/4,sum(r[3] for r in L)/6]),flush=True)
        await go('저주 지금','x',C,[]);await go('저주 전염1','x',C,[A]);await go('저주 전염1+범위','x',C,[A,R1]);await go('저주 전염1+범위+위력','x',C,[A,R1,H]);await go('지배','c',D,[]);await go('파괴','f',F,[])
        print(pg.er[:2])
asyncio.run(main())
