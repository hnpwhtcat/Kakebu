import sys,json
from ptestN import *
import ptestN
PORT=sys.argv[1];MODE=sys.argv[2] if len(sys.argv)>2 else 'all'
SEED="window.__s=12345;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};"
async def boot2(p):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':390,'height':844});pg.er=[]
    pg.on('pageerror',lambda e:pg.er.append(str(e)[:200]))
    await pg.goto(f'http://localhost:{PORT}/index.html');await pg.wait_for_function('ASSET.ready',timeout=90000)
    await pg.evaluate("()=>{SAVE.name='한';SAVE.seenVer=PATCH[0].v;SAVE.sfx=false;SAVE.bgm=false;window.requestAnimationFrame=()=>0}")
    await pg.evaluate(open('t21.js').read()+'\n;'+open('t22.js').read()+'\n;'+ptestN.HP+';0');return pg
ONE="""([t,dist,mv,map])=>{@@S PGO(map,{});G.test=false;G.hpAt=9999;G.hpDone=1;for(const e of E)e.dead=true;E=[];EB=[];P.maxhp=P.hp=1e7;const e=spawnE(t,P.x+dist,P.y);e.spawnT=0;e.hvCd=999;e.x=P.x+dist;e.y=P.y;let tot=0,n=0,sh=0;const pre=new Set();const sp=P.spd;
 for(let i=0;i<450;i++){P.swing=99;G.paused=false;G.lvQ=G.lvS=0;if(mv){const dir=(Math.floor(i/36)%2)?1:-1;P.y+=dir*sp/30;P.moving=true}for(const b of EB)if(!pre.has(b)){pre.add(b);sh++}const h=P.hp;update(1/30);if(h-P.hp>0){tot+=h-P.hp;n++}e.hp=e.max;for(const o of E)if(o!==e)o.dead=true}return [Math.round(tot),n,sh]}""".replace("@@S",SEED,1)
SIM="""([map,B])=>{@@S PGO(map,B);let pot=0;const T={};for(let i=0;i<30*240;i++){PBOT(i);for(const e of E)if(!e.dead&&!e.__c){e.__c=1;T[e.type]=(T[e.type]||0)+1}if(P.hp<P.maxhp*.35){P.hp+=P.maxhp*.35;pot++}if(P.dead||G.over)break}
 return JSON.stringify({tk:Math.round(TKL.tk||0),pot,src:Object.entries(TKL).filter(x=>x[0]!=='tk').sort((a,b)=>b[1]-a[1]).slice(0,10).map(([k,v])=>k+':'+(v|0)).join(' ')})}""".replace("@@S",SEED,1)
L=[('archer','grave'),('mArcher','grave'),('mXbow','grave'),('mPriest','grave'),('mImp','grave'),('mDig','grave'),('mIce','ice'),('fmage','ice'),('orcar','ice'),('fassn','ice'),('yetiN','ice'),('yeti','ice'),('rmar','prairie'),('fhero','grave'),('lich','ice')]
async def main():
    async with async_playwright() as p:
        pg=await boot2(p);out={}
        if MODE in('all','one'):
            for t,m in L:
                ok=await pg.evaluate(f"()=>!!ED['{t}']")
                if not ok:continue
                out[t]=[await pg.evaluate(ONE,[t,110,0,m]),await pg.evaluate(ONE,[t,110,1,m])]
                print(t,out[t],flush=True)
        if MODE in('all','sim'):
            for m in ('prairie','grave','ice'):
                for k in ('파괴','저주'):
                    r=await pg.evaluate(SIM,[m,B[k]]);print('SIM',m,k,r,flush=True)
        print('ERR',pg.er[:3])
if __name__=="__main__":asyncio.run(main())
