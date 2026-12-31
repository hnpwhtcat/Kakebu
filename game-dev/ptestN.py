import asyncio,io,sys
from playwright.async_api import async_playwright
from PIL import Image
HP=r"""
window.PGO=(map,B,lv)=>{START0=map;go();stp(2,inv);clr();G.hd=null;G.test=false;P.lv=lv||17;P.s2un=true;P.xpN=1e12;G.dkN=3;P.subs=Object.assign({atkp:3,aspd2:3,hpp:3,armr:2,area:1,bwall:1,landslide:2},B);G.mt=365;G.t=300;G.pt=320;G.hdI=2;G.b1=G.b1k=true;recalc();P.hp=P.maxhp;P.pot=0;P.dkT=0;G.hpR=1;G.hpAt=364;G.riftDone=true;G.duMet=1;G.advDone=true;G.asDone=true;G.sgDone=1;DMG={};window.TKL={};};
window.PBOT=(i)=>{if(!HPV&&!G.hpDone&&i<3){const T={prairie:['goblin','orc','bandit','kobold'],grave:['ghoul','archer','bshield','robber'],ice:['fsoldier','fsoldier','fsoldier','fsoldier']}[G.map];for(let k=0;k<5;k++){const a=(i*5+k)/15*6.28,e=spawnE(T[k%4],P.x+Math.cos(a)*(50+k*7),P.y+Math.sin(a)*(60+k*9));e.spawnT=0}}G.paused=false;G.lvQ=G.lvS=0;const L=E.filter(e=>!e.dead&&!e.hpI&&(e.d.hero||!HPV));const pr=window.PRI||{elis:0,kail:40,balt:20,leon:30,exo:15};let T=null,b=1e9;for(const e of L){const d=Math.hypot(e.x-P.x,e.y-P.y)+(e.d.hero?pr[e.type]*.6:0);if(d<b){b=d;T=e}}
 let vx=0,vy=0;if(T){const dx=T.x-P.x,dy=T.y-P.y,d=Math.hypot(dx,dy);if(d>16){vx=dx/d;vy=dy/d}P.f=dx<0?-1:1;P.aimD=Math.atan2(dy,dx);if((!HPV||HPV.st==='on')&&i%4===0&&!P.jmp&&!P.dkFlt&&!P.dpT&&!P.roT){if(P.dkT>0&&P.dpC)dpNext();else if(P.dkT>0&&P.roC&&G.t>=P.roC.a)roNext();else if(P.dkT>0&&P.flC&&!P.flP&&!P.flU)flNext();else if(P.dkT>0&&P.lsC&&G.t>=P.lsC.a)lsNext();else if(P.dkT>0&&P.lgc&&P.lgc.until>G.t&&!P.lng)lgNext();else if(P.dkT>0&&P.jmpW>G.t)jumpSlam();else if(P.dkT>0&&P.mwW&&P.mwW.until>G.t&&G.t>P.mwW.until-2.4){P.mwK=P.mwW.K;P.mwW=null;mawNext();P.mwK=null}else if(P.dkT>0&&typeof HV!=='undefined'&&HV&&HV.k===0&&HV.wait>G.t&&G.t>HV.wait-2.4)hvNext();else if(d<70&&i%12===0)for(const b of Object.keys(P.subs)){if(!SK[b]||SK[b].t!=='b'||!CHG[b])continue;if(!(P[CHG[b].cd]>0)&&!P.lng&&!P.glide){useBtn(b,.7,null);break}}}}
 for(const w of WARN)if(w.k==='c'&&Math.hypot(w.x-P.x,(w.y-P.y-8)*1.2)<w.r+4&&w.t/w.life>.35&&i%10<7){const q=Math.hypot(w.x-P.x,w.y-P.y)||1;vx=-(w.x-P.x)/q||1;vy=-(w.y-P.y)/q;break}
 if(!P.dkFlt&&!P.jmp){P.x+=vx*P.spd/30;P.y+=vy*P.spd/30}P.moving=!!(vx||vy);const h=P.hp;P.inv=Math.min(P.inv,.6);update(1/30);const ls=h-P.hp;if(ls>0){TKL.tk=(TKL.tk||0)+ls;const k=G.lastBy||'?';TKL[k]=(TKL[k]||0)+ls;}};
"""
B={'파괴':dict(flame=4,lunge=4,desecrate=4,thunder=4,boneburst=3),'지배':dict(dpull=4,roar=4,cspear=4,grasp=4,frost=4),'저주':dict(dfog=4,rmark=4,curse=4,breath=4,bspike=3)}
async def boot(p):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);pg.er=[]
    pg.on('pageerror',lambda e:pg.er.append(str(e)+(e.stack or '')[:300]))
    await pg.goto('http://localhost:8132/index.html');await pg.wait_for_function('ASSET.ready',timeout=90000)
    await pg.evaluate("()=>{SAVE.name='한';SAVE.seenVer=PATCH[0].v;SAVE.sfx=false;SAVE.bgm=false;window.requestAnimationFrame=()=>0}")
    await pg.evaluate(open('t21.js').read()+'\n;'+open('t22.js').read()+'\n;'+HP+';0');return pg
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        for k,v in B.items():
            for m in ('prairie','grave','ice'):
                print(k,m,await pg.evaluate("""([m,B])=>{PGO(m,B);let i=0,o=[],s=null,pot=0,mn=1;const HH={};for(;i<30*200;i++){PBOT(i);if(HPV&&HPV.st!==s){s=HPV.st;o.push(s+G.t.toFixed(0))}if(HPV&&HPV.st==='on')for(const e of E)if(e.d.hero)HH[e.type]=e.max;if(P.hp<P.maxhp*.35){P.hp+=P.maxhp*.35;pot++}mn=Math.min(mn,P.hp/P.maxhp);if(P.dead||G.over){o.push('DEAD');break}if(HPV&&HPV.rw)break}
                 const V=HPV||{};return JSON.stringify({o,T:V.T&&+V.T.toFixed(1),rev:V.rev,run:V.run,bod:V.bod&&V.bod.map(b=>b.k).join(),pot,maxhp:P.maxhp|0,HH,tk:Object.entries(TKL).map(([k,v])=>k+(v|0)).join(' '),P:P.pot,ls:P.subs.landslide,dk:P.dkDur,mt:G.mt|0,mons:E.filter(e=>!e.dead).length})}""",[m,v]),flush=True)
        print('ERR',pg.er[:4])
if __name__=='__main__':asyncio.run(main())
