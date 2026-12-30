from ptestN import *
JS=r"""()=>{const O={};const cnt=()=>{const c={};for(let i=0;i<2000;i++){const n=genOptions(null,'k').filter(o=>o.k==='sk').map(o=>FAM[o.id]||'-').sort().join('');c[n]=(c[n]||0)+1}return JSON.stringify(c)};
PGO('prairie',{});P.main=null;P.subs={thunder:1,grulok:1,curse:1};P.fam=famN();O.cards=cnt();P.main='f';P.subs={thunder:1,grulok:1,flame:1,curse:1,rmark:1,roar:1};P.fam=famN();O.main=cnt();
const nw={};for(let i=0;i<3000;i++){const o=chestOpts();if(o&&o.nw){const k=FAM[o.id]||'s';nw[k]=(nw[k]||0)+1}}O.chest=JSON.stringify(nw);O.rune=genOptions(null,'k').some(o=>o.id==='desecrate');
P.maxhp=200;P.hp=195;P.pot=9;P.potCd=0;P.mpMax=100;P.mp=20;state='play';G.paused=false;G.over=false;const L=[];const st=()=>L.push([P.hp,Math.round(P.mp),P.pot].join('/'));st();drinkPot();st();P.potCd=0;drinkPot();st();G.t+=.6;P.potCd=0;drinkPot();st();P.mp=100;P.potCd=0;drinkPot();st();O.pot=L.join(' ');
P.subs={desecrate:3,flame:1};G.lvQ=1;G.dmgBy={a:5};G.test=false;HPV=null;BF=null;DU=null;G.boss=null;P.dead=false;P.revT=0;O.can=canSave();saveRun();const R=JSON.parse(localStorage.getItem(RKEY)||'null');O.sv=!!R;if(R){loadRun();O.ld=[P.subs.desecrate,P.subs.flame,G.lvQ,JSON.stringify(G.dmgBy)].join()}
return O}"""
async def main():
    async with async_playwright() as p:
        pg=await boot(p);r=await pg.evaluate(JS)
        for k,v in r.items():print(k,v)
        print(await pg.evaluate("()=>{PGO('ice',{});G.over=false;G.portals=[];FIN=null;const e=spawnE('lich',P.x+60,P.y);mapCleared(e);return [G.portals.length]}"));await pg.wait_for_timeout(2600);print('fin',await pg.evaluate("()=>{const a=!!FIN;for(let i=0;i<30*9;i++)update(1/30);return [a,G.over,G.finDie,$('scrResult').classList.contains('on')]}"));print(pg.er[:3])
        await pg.evaluate("()=>{$('scrResult').classList.remove('on');PGO('prairie',{});FIN=null;P.main=null;P.subs={thunder:1,grulok:1,curse:1};P.free={thunder:1};P.fam=famN();G.lvQ=1;G.lvS=0;LVO={k:null,s:null};showLevelUp()}")
        await pg.wait_for_timeout(900);await pg.screenshot(path='/tmp/c1.png')
asyncio.run(main())
