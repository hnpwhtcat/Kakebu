from m352 import *
async def m():
    async with async_playwright() as p:
        pg=await boot2(p)
        print(await pg.evaluate("""()=>{PGO('grave',{},20);P.subs={};recalc();G.test=false;for(const e of E)e.dead=true;E=[];P.hp=P.maxhp;P.inv=0;P.mgT=4;P.debt=0;hurtP(P.maxhp*.9,false,null);const a=Math.round(P.debt);
 P.mgT=0;P.debt=0;P.inv=0;P.hp=P.maxhp;poisonP(6,3);bleedP(6,3);for(let i=0;i<90;i++){G.paused=false;update(1/30);for(const e of E)e.dead=true}
 return JSON.stringify({maxhp:P.maxhp,capDebt:a,by:G.dmgBy})}"""))
        # 보스 진행 속도 목표(45초에 100%)로 때릴 때 6초 동안 갚는 양: 보스 체력의 13% 를 6초에 나눠 가함
        print(await pg.evaluate("""()=>{const bk='gkeeper';PGO('grave',{},20);P.subs={};recalc();G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];const b=spawnE(bk,P.x+60,P.y);b.spawnT=0;G.boss=b;P.debt=100;P.mgT=0;P.mgPay=0;const d0=P.debt;
 for(let i=0;i<6;i++)hitE(b,b.max*.13/6,P.x,P.y,0);return JSON.stringify({maxhp:P.maxhp,debt0:d0,left:Math.round(P.debt),bhp:SV('bhp')})}"""))
        print('ERR',pg.er[:3])
asyncio.run(m())
