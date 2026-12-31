import sys,io,os,asyncio,json
from PIL import Image
sys.argv=[sys.argv[0],'8136'];sys.path.insert(0,'/home/user/kakebu/game-dev')
from m352 import boot2,async_playwright
CL="document.querySelectorAll('.on').forEach(x=>{if(x.id&&x.id!=='cv'&&!/^sk|hud|joy/.test(x.id))x.classList.remove('on')});state='play';G.paused=false;G.lvQ=G.lvS=0;"
BOT="PBOT(window.BI=(window.BI||0)+1);"+CL+"P.hp=P.maxhp;P.dkT=0;G.dkDim=0;"
STILL="G.paused=false;update(1/30);"+CL+"P.hp=P.maxhp;P.dkT=0;G.dkDim=0;"
BASE="window.__s=11;Math.random=()=>{window.__s=(window.__s*1103515245+12345)&0x7fffffff;return window.__s/0x7fffffff};Object.assign(SAVE,{nums:true});CAST0=1;PGO('grave',{dpull:4,roar:4,cspear:4,grasp:4,frost:4},14);for(let i=0;i<20;i++){G.paused=false;update(1/30)}"+CL
SC={
 'army':[(BASE+"G.b1=G.b1k=false;G.mt=G.pt=209;P.x=CSL.gx;P.y=CSL.gy+560;for(const e of E)silentRemove(e);",STILL,56,2),
         ("",STILL,40,2),
         ("for(let i=0;i<60;i++){const c=G.csCh;if(c&&!c.dead){const dx=c.x-P.x,dy=c.y+18-P.y,d=Math.hypot(dx,dy);if(d>20){P.x+=dx/d*2;P.y+=dy/d*2}}"+STILL+"}","const c=G.csCh;if(c&&!c.dead){const dx=c.x-P.x,dy=c.y+18-P.y,d=Math.hypot(dx,dy);if(d>26){P.x+=dx/d*P.spd/30;P.y+=dy/d*P.spd/30}}"+BOT,45,2),
         ("if(G.csCh)G.csCh.hp=1;for(let i=0;i<40;i++){"+BOT+"}",BOT,44,2)],
 'gate':[(BASE+"G.b1=G.b1k=false;G.mt=300;G.cs=2;G.csRk=4;G.csDuel=2;G.csP=1;CSL.ram.y=CSL.gy+36;P.x=CSL.gx+30;P.y=CSL.gy+150;csArmyFill(4);for(let i=0;i<60;i++){"+STILL+"}",BOT,45,2),
         ("if(G.boss)G.boss.hp=1;for(let i=0;i<20;i++){"+BOT+"}",BOT,55,2)],
 'court':[(BASE+"const C=CSL;G.mt=345;G.cs=3;G.b1=G.b1k=true;G.csGate=1;G.csIn=1;G.csRk=4;G.csDuel=2;C.ram.y=C.gy+36;P.x=C.gx-240;P.y=C.gy-250;for(const e of E)silentRemove(e);csArmyFill(4);","const q=CSL.py[0];if(Math.hypot(P.x-q.x,P.y-q.y)>60){const dx=q.x-P.x,dy=q.y+30-P.y,d=Math.hypot(dx,dy);P.x+=dx/d*P.spd/30;P.y+=dy/d*P.spd/30}"+BOT,70,2),
          ("for(const e of E)if(e.pyG===0)e.hp=1;for(let i=0;i<30;i++){"+BOT+"}const q=CSL.py[0];if(q.e)q.e.hp=1;",BOT,45,2)],
 'throne':[(BASE+"const C=CSL;G.mt=600;G.cs=3;G.b1=G.b1k=true;G.csGate=1;G.csIn=1;G.csRk=4;G.pyS='444';for(const q of C.py)q.st=4;G.csDoor=1;P.x=C.gx;P.y=C.yT+10;for(const e of E)silentRemove(e);for(let i=0;i<40;i++){P.y-=1;"+STILL+"}",BOT,55,2),
           ("for(const e of E)if(e.csAn)e.hp=1;for(let i=0;i<40;i++){"+BOT+"}",BOT,60,2)],
}
async def main(name):
    async with async_playwright() as p:
        pg=await boot2(p);F=[]
        for setup,step,n,K in SC[name]:
            if setup:await pg.evaluate("()=>{"+setup+"}")
            for i in range(n):
                await pg.evaluate("()=>{for(let k=0;k<"+str(K)+";k++){"+step+"}render()}")
                F.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').crop((0,60,390,780)))
        print(name,'ERR',pg.er[:3])
    P_=[f.resize((int(f.width*.62),int(f.height*.62)),Image.LANCZOS).quantize(72,dither=0) for f in F[::2]]
    out='/mnt/project-files/v1236/'+name+'.gif';P_[0].save(out,save_all=True,append_images=P_[1:],duration=120,loop=0);print(out,len(P_),os.path.getsize(out)//1024,'KB')
    S=Image.new('RGB',(F[0].width*4//2,F[0].height//2))
    for j,i in enumerate([0,len(F)//3,2*len(F)//3,len(F)-1]):S.paste(F[i].resize((F[0].width//2,F[0].height//2)),(j*F[0].width//2,0))
    S.save('/tmp/g_'+name+'.png')
asyncio.run(main(os.environ['N']))
