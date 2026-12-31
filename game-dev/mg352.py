import sys
from m352 import *
T="""([atk,mode])=>{window.__s=99;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};
 const bk=Object.keys(ED).find(k=>ED[k].name==='묘지기');PGO('grave',{},20);P.subs={dpull:2,cspear:3,grasp:3,aspd2:5,armr:3};G.mt=G.t=G.pt=348;recalc();G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];WARN=[];HZ=[];
 const b=spawnE(bk,P.x+20,P.y);b.spawnT=0;G.boss=b;P.hp=Math.round(P.maxhp*.8);const h0=P.hp;state='play';let used=0,dead=0,tdead=null;
 for(let i=0;i<30*10;i++){if(!atk)P.swing=99;G.paused=false;G.lvQ=G.lvS=0;if(i===mode){P.gcd=0;P.mp=100;mortgageOn();used=P.mgT>0?1:0}P.pot=0;update(1/30);if(P.dead||G.over||P.hp<=0){dead=1;tdead=i/30;break}for(const o of E)if(o!==b&&!o.d.boss)o.dead=true}
 let rec='';try{rec=repText('dead')}catch(x){rec='ERR '+x}
 const di=deathInfo();return rec.split(String.fromCharCode(10)).filter(l=>/받은 피해|영혼 저당|마지막 5초/.test(l)).join(' // ')+' ## '+JSON.stringify({bk,used,dead,tdead,hp:Math.round(P.hp),h0,max:P.maxhp,debt:Math.round(P.debt||0),by:G.lastBy,di:{tot:di.tot,L:di.L},cap:G.capN||0,mg:[G.mgN,G.mgSt,G.mgK,G.mgB,G.mgHp,G.mgMax].map(x=>Math.round(x||0)),boss:Math.round(b.hp/b.max*100)})}"""
async def m():
    async with async_playwright() as p:
        pg=await boot2(p)
        fn=await pg.evaluate("()=>Object.keys(window).filter(k=>/Log|Rec|rec/.test(k)&&typeof window[k]==='function').slice(0,30).join(',')")
        print(fn)
        for atk in (0,1):
            for md in (-1,30):
                print('attack' if atk else 'idle','mortgage' if md>=0 else 'none',await pg.evaluate(T,[atk,md]),flush=True)
        print('ERR',pg.er[:3])
asyncio.run(m())
