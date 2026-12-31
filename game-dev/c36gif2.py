# v12.36 GIF: 폰 해상도(DPR3)로 찍어 CSS 크기로 줄임. N=장면 이름
import sys,io,os,asyncio
from PIL import Image
port='8136';sys.argv=[sys.argv[0],port];os.chdir('/home/user/kakebu/game-dev');sys.path.insert(0,'.')
from m352 import async_playwright
import ptestN
CL="document.querySelectorAll('.on').forEach(x=>{if(x.id&&x.id!=='cv'&&!/^sk|hud|joy/.test(x.id))x.classList.remove('on')});state='play';G.paused=false;G.lvQ=G.lvS=0;"
KEEP="P.hp=Math.max(P.hp,P.maxhp*.6);"
BOT="PBOT(window.BI=(window.BI||0)+1);"+CL+KEEP
STILL="G.paused=false;update(1/30);"+CL+KEEP
GO="const c=G.csCh;if(c&&!c.dead){const dx=c.x-P.x,dy=c.y+18-P.y,d=Math.hypot(dx,dy);if(d>26){P.x+=dx/d*P.spd/30;P.y+=dy/d*P.spd/30}}"
BASE="window.__s=11;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};Object.assign(SAVE,{nums:true});CAST0=1;PGO('grave',{dpull:4,roar:4,cspear:4,grasp:4,frost:4},14);for(let i=0;i<20;i++){G.paused=false;update(1/30)}"+CL
HIDE="$('toast').style.display='none';"
BASE0=BASE.replace("14);for(let i=0;i<20;i++)","14);G.mt=G.pt=150;for(let i=0;i<20;i++)")
JUMP=lambda st:"csJump(%d)"%st
# (사전 js, 기다림?, 매 칸 js, 칸 수, 칸당 갱신 수)
SC={
 'army_opening':[(BASE0+"G.b1=G.b1k=false;G.mt=G.pt=185;P.x=CSL.gx+160;P.y=CSL.gy+760;for(let i=0;i<30;i++){"+STILL+"}G.mt=210;",0,STILL,70,3)],
 'duel':[(BASE+HIDE+"G.b1=G.b1k=false;G.mt=210;for(let i=0;i<40;i++){"+STILL+"}if(G.csCam){G.csCam.skip=1}for(let i=0;i<40;i++){"+STILL+"}if(G.csCh)G.csCh.hp=G.csCh.max*.3;",0,GO+BOT,80,5)],
 'ranks':[(BASE+HIDE+"G.b1=G.b1k=false;G.mt=210;for(let i=0;i<40;i++){"+STILL+"}if(G.csCam)G.csCam.skip=1;for(let i=0;i<40;i++){"+STILL+"}if(G.csCh)G.csCh.hp=1;for(let i=0;i<30;i++){"+GO+BOT+"}",0,BOT,80,3)],
 'gatekeeper_gate':[(BASE+HIDE+"G.b1=G.b1k=false;G.mt=210;for(let i=0;i<40;i++){"+STILL+"}if(G.csCam)G.csCam.skip=1;for(let i=0;i<40;i++){"+STILL+"}if(G.csCh)G.csCh.hp=1;for(let i=0;i<20;i++){"+STILL+"}for(const e of E)if(e.rk)silentRemove(e);P.x=CSL.gx+20;P.y=CSL.gy+200;for(let i=0;i<120;i++){"+STILL+"}if(G.boss)G.boss.hp=G.boss.max*.56;",0,BOT,90,5)],
 'court':[(BASE+HIDE+"const C=CSL;G.mt=345;G.cs=3;G.b1=G.b1k=true;G.csGate=1;G.csIn=1;G.csRk=4;G.csDuel=2;G.csCam=null;C.ram.y=C.gy+36;P.x=C.gx-200;P.y=C.gy-230;for(const e of E)silentRemove(e);csArmyFill(4);csGateSync();for(let i=0;i<20;i++){"+STILL+"}",0,"const q=CSL.py[0];if(Math.hypot(P.x-q.x,P.y-q.y)>60){const dx=q.x-P.x,dy=q.y+30-P.y,d=Math.hypot(dx,dy);P.x+=dx/d*P.spd/30;P.y+=dy/d*P.spd/30}"+BOT,80,4)],
 'throne_chains':[(BASE+HIDE+"const C=CSL;G.mt=600;G.cs=3;G.b1=G.b1k=true;G.csGate=1;G.csIn=1;G.csRk=4;G.csDuel=2;G.csCam=null;G.pyS='444';for(const q of C.py){q.st=4;q.ut=-9}G.csDoor=1;P.x=C.gx;P.y=C.yT+10;for(const e of E)silentRemove(e);csGateSync();for(let i=0;i<40;i++){P.y-=2;"+STILL+"}P.y=C.tyT+235;for(let i=0;i<10;i++){"+STILL+"}for(const e of E)if(e.csAn)e.hp=e.max*.3;",0,BOT,80,5)],
 'king_death':[(BASE+HIDE+"const C=CSL;G.mt=600;G.cs=3;G.b1=G.b1k=true;G.csGate=1;G.csIn=1;G.csRk=4;G.csDuel=2;G.csCam=null;G.pyS='444';for(const q of C.py){q.st=4;q.ut=-9}G.csDoor=1;P.x=C.gx;P.y=C.yT+10;for(const e of E)silentRemove(e);csGateSync();for(let i=0;i<40;i++){P.y-=2;"+STILL+"}P.y=C.tyT+170;for(let i=0;i<10;i++){"+STILL+"}for(const e of E)if(e.csAn)e.hp=0;for(let i=0;i<70;i++){"+STILL+"}for(const e of E)if(e.minion)silentRemove(e);SAY.length=0;FX.length=0;if(G.boss){P.x=G.boss.x+34;P.y=G.boss.y+26;}",0,"if(!window.KD){window.KD=(window.KD||0)}window.KD++;if(window.KD===25&&G.boss){G.boss.hp=1;(SRC='atk',hitE)(G.boss,1e6,P.x,P.y,0)}"+STILL,90,2)],
 'throne_duel':[(BASE+HIDE+"const C=CSL;G.mt=600;G.cs=3;G.b1=G.b1k=true;G.csGate=1;G.csIn=1;G.csRk=4;G.csDuel=2;G.csCam=null;G.pyS='444';for(const q of C.py){q.st=4;q.ut=-9}G.csDoor=1;P.x=C.gx;P.y=C.yT+10;for(const e of E)silentRemove(e);csGateSync();for(let i=0;i<40;i++){P.y-=2;"+STILL+"}P.y=C.tyT+235;for(let i=0;i<10;i++){"+STILL+"}for(const e of E)if(e.csAn)e.hp=0;for(let i=0;i<6;i++){"+STILL+"}if(G.boss)G.boss.hp=G.boss.max*.3;",0,BOT,90,5)],
}
async def boot(p):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=3);pg.er=[]
    pg.on('pageerror',lambda e:pg.er.append(str(e)[:200]))
    await pg.goto(f'http://localhost:{port}/index.html');await pg.wait_for_function('ASSET.ready',timeout=90000)
    await pg.evaluate("()=>{SAVE.name='한';SAVE.seenVer=PATCH[0].v;SAVE.sfx=false;SAVE.bgm=false;window.requestAnimationFrame=()=>0}")
    await pg.evaluate(open('t21.js').read()+'\n;'+open('t22.js').read()+'\n;'+ptestN.HP+';0');return pg
async def main(name):
    async with async_playwright() as p:
        pg=await boot(p);F=[]
        if name=='army_opening':await pg.evaluate("()=>{"+SC[name][0][0]+"}");await pg.wait_for_timeout(2600);SC[name][0]=('',0)+SC[name][0][2:]
        for job in SC[name]:
            if len(job)==5:pre,wait,step,n,K=job
            else:pre,step,wait,_,n,K=job
            await pg.evaluate("()=>{"+pre+"}")
            if wait:await pg.wait_for_timeout(700);continue
            for i in range(n):
                await pg.evaluate("()=>{for(let k=0;k<"+str(K)+";k++){"+step+"}render()}")
                F.append(Image.open(io.BytesIO(await pg.screenshot(scale='css'))).convert('RGB').crop((0,100,390,760)))
        print(name,'ERR',pg.er[:3])
    P_=[f.resize((int(f.width*.62),int(f.height*.62)),Image.LANCZOS).quantize(80,dither=0) for f in F]
    out='/mnt/project-files/v1236/'+name+'.gif';P_[0].save(out,save_all=True,append_images=P_[1:],duration=100,loop=0);print(out,len(P_),os.path.getsize(out)//1024,'KB')
    w,h=F[0].width//2,F[0].height//2;S=Image.new('RGB',(w*4,h))
    for j,i in enumerate([0,len(F)//3,2*len(F)//3,len(F)-1]):S.paste(F[i].resize((w,h)),(j*w,0))
    S.save('/tmp/g_'+name+'.png')
asyncio.run(main(os.environ['N']))
