/* ==== v12.36 검은 왕성 ==== */
const SG36=new Image(),CG36=new Image(),BS36=new Image();BS36.src='assets/bs36.webp?v=__BSV__';SG36.src='assets/sg36.webp?v=__SGV__';CG36.src='assets/cg36.webp?v=__CGV__';
/* 맵 목록: 새 맵은 여기에 한 줄 + 인장 그림 칸 하나. 인장은 서로 다른 맵 SEALNEED개 */
const SEALM=[['prairie',0],['grave',1],['ice',2]],SEALNEED=3;let CAST0=0,CSL=null;
function seals(){if(!SAVE.seal)SAVE.seal={};if(!SAVE.sealMig){SAVE.sealMig=1;for(const [m] of SEALM)if(SAVE.mapClr&&SAVE.mapClr[m])SAVE.seal[m]=1}return SAVE.seal}
function sealN(){const S=seals();return SEALM.filter(a=>S[a[0]]).length}
function sealIdx(m){const r=SEALM.find(a=>a[0]===m);return r?r[1]:-1}
function csPct(mt){mt=mt||0;if(!G||!G.cast)return Math.min(100,mt/6);return Math.min(100,mt<=210?mt/6:mt<=300?35+(mt-210)/90*25:60+(mt-300)/300*40)}
function qb36(k,x,y,o){let q=QB36[k];if(!q){const m=/^(.*?)(\d)$/.exec(k);if(m)for(let i=+m[2]-1;i>=0&&!q;i--)q=QB36[m[1]+i];if(!q)for(let i=+((m||[])[2]||0)+1;i<6&&!q;i++)q=QB36[m[1]+i]}if(!q||!BS36.complete||!BS36.naturalWidth)return false;o=o||{};const s=(q[6]||1)/3*(o.s||1),X=LX(x),Y=LY(y);lc.save();if(o.a!=null)lc.globalAlpha=o.a;lc.translate(X,Y);if(o.rot)lc.rotate(o.rot);if(o.fl)lc.scale(-1,1);lc.drawImage(BS36,q[0],q[1],q[2],q[3],-q[4]*s,-q[5]*s,q[2]*s,q[3]*s);if(o.fla>0){lc.globalCompositeOperation='lighter';lc.globalAlpha=o.fla;lc.drawImage(BS36,q[0],q[1],q[2],q[3],-q[4]*s,-q[5]*s,q[2]*s,q[3]*s)}lc.restore();return true}
const qw=k=>Q36[k]?Q36[k][2]/3:0,qh=k=>Q36[k]?Q36[k][3]/3:0;
function q36(k,x,y,o){const q=Q36[k];if(!q||!SG36.complete||!SG36.naturalWidth)return;o=o||{};const s=(o.s||1)/3,X=LX(x),Y=LY(y);lc.save();if(o.a!=null)lc.globalAlpha=o.a;lc.translate(X,Y);if(o.rot)lc.rotate(o.rot);if(o.fl)lc.scale(-1,1);if(o.add)lc.globalCompositeOperation='lighter';lc.drawImage(SG36,q[0],q[1],q[2],q[3],-q[4]*s*(o.sx||1),-q[5]*s,q[2]*s*(o.sx||1),q[3]*s);lc.restore()}
function csInit(){G.cast=1;G.csx=G.sx||0;G.csy=(G.sy||0)-900;G.cs=0;G.csP=0;G.csGate=0;G.pyS='000';G.csDoor=0;G.riftDone=true;G.hpDone=1;G.csT0=0;G.csHurt=0;csSync()}
function csSync(){if(!G||!G.cast){CSL=null;return}if(G.csx==null){if(G.sx==null){CSL=null;return}csInit();return}if(!G.pyS)G.pyS='000';const gx=G.csx,gy=G.csy,C={gx,gy,x0:gx-420,x1:gx+420,yT:gy-600,yB:gy,tx0:gx-180,tx1:gx+180,tyT:gy-900,pcs:[],cir:new Map(),ar:[],py:[],pl:[],pr:[],ram:{y:gy+640,t:0,hit:0},arw:[],gcc:new Map()};CSL=C;
 const add=(k,x,y,o)=>{const p=Object.assign({k,x:Math.round(x),y:Math.round(y)},o||{});C.pcs.push(p);return p},cir=(x,y,r,f)=>{const q=Object.assign({x,y,by:y,r,st:1},f||{});const kk=Math.floor(x/40)+','+Math.floor(y/40);let a=C.cir.get(kk);if(!a)C.cir.set(kk,a=[]);a.push(q);return q};
 const ww=qw('wf0')-2,gw=qw('gate0');
 /* 남쪽 벽 + 성문 */
 C.gateP=add('gate0',gx,gy+8,{gate:1});
 /* 벽 조각은 제 폭대로 이어 붙임 (틈 없이) */const wrow=(xa,s,xe,y,sd)=>{let x=xa,i=0;while(s<0?x>xe:x<xe){const k='wf'+((i*sd+(s>0?3:0))%4),w=qw(k)-4;add(k,x+s*w/2,y);x+=s*w;i++}};
 for(const s of [-1,1])wrow(gx+s*(gw/2-6),s,s<0?C.x0+30:C.x1-30,gy,7);
 add('tw0',C.x0,gy+10);add('tw1',C.x1,gy+10);add('tw2',gx-250,gy+6);add('tw2',gx+250,gy+6);
 /* 북쪽 벽 (안뜰) + 왕좌의 방 문 */
 const dw=qw('dr0');C.doorP=add('dr3',gx,C.yT+2,{door:1});
 for(const s of [-1,1])wrow(gx+s*(dw/2-4),s,s<0?C.x0+20:C.x1-20,C.yT,5);
 add('tw0',C.x0,C.yT+10);add('tw1',C.x1,C.yT+10);
 /* 옆 벽 */
 const vh=qh('wv0'),st=vh*.5;for(const x of [C.x0,C.x1])for(let y=C.yT+st*1.2;y<gy-20;y+=st)add(x<gx?'wv0':'wv1',x,y);
 /* 왕좌의 방 */
 for(const s of [-1,1])wrow(gx,s,s<0?C.tx0+10:C.tx1-10,C.tyT,3);
 for(const x of [C.tx0,C.tx1])for(let y=C.tyT+st*1.2;y<C.yT-10;y+=st)add(x<gx?'wv0':'wv1',x,y);
 add('tw2',C.tx0,C.tyT+8);add('tw2',C.tx1,C.tyT+8);
 C.thr=add('th2',gx,C.tyT+64,{thr:1});{/* 붉은 융단: 문에서 왕좌까지 */const yA=C.tyT+96,yB=C.yT-14,hT=qh('rugT'),hM=qh('rugM')-1,hB=qh('rugB');add('rugT',gx,yA+hT,{flat:1});let y=yA+hT;while(y+hM<yB-hB){add('rugM',gx,y+hM,{flat:1});y+=hM}add('rugB',gx,yB,{flat:1})}
 for(const s of [-1,1]){add('br0',gx+s*52,C.tyT+66,{brz:1});add('br0',gx+s*118,C.yT-64,{brz:1});add('bn0',gx+s*90,C.tyT+8,{});}
 for(const [x,y] of [[gx-76,C.tyT+128],[gx+76,C.tyT+128],[gx-76,C.yT-84],[gx+76,C.yT-84]]){const p=add('pl0',x,y,{pil:1,hp:4,st:0});C.pl.push(p);p.c=cir(x,y-2,10,{pl:p})}
 /* 충돌: 벽 띠 */
 const row=(xa,xb,y,f)=>{for(let x=xa;x<=xb;x+=11)cir(x,y,9,f&&f(x))};
 for(const y of [gy-2,gy-30,gy-58])row(C.x0-12,C.x1+12,y,x=>Math.abs(x-gx)<26?{gt:1}:null);
 row(C.x0-12,C.x1+12,C.yT-2,x=>Math.abs(x-gx)<26?{dr:1}:null);row(C.x0-12,C.x1+12,C.yT-26,x=>Math.abs(x-gx)<26?{dr:1}:null);
 for(const x of [C.x0,C.x1])for(let y=C.yT;y<=gy;y+=11){cir(x-10,y,9);cir(x,y,9);cir(x+10,y,9)}
 row(C.tx0,C.tx1,C.tyT-2);row(C.tx0,C.tx1,C.tyT+20);for(const x of [C.tx0,C.tx1])for(let y=C.tyT;y<=C.yT;y+=11){cir(x-8,y,9);cir(x+8,y,9)}
 /* 안뜰 소품: 기둥 둘레와 벽가에 조금 (가운데 길은 비움) */
 for(const [k,dx,dy] of [['pp23',-232,-298],['pp21',-306,-362],['pp23',232,-300],['pp21',306,-362],['pp20',-62,-444],['pp22',64,-452],['pp33',-382,-548],['pp01',366,-556],['pp23',170,-566],['pp11',-372,-150],['pp20',-176,-112],['pp32',380,-120]]){if(!Q36[k])continue;add(k,gx+dx,gy+dy,{prop:1});cir(gx+dx,gy+dy-3,8)}
 /* 봉인 기둥 */
 const PYP=[[gx-270,gy-330],[gx+270,gy-330],[gx,gy-470]];PYP.forEach(([x,y],i)=>{const s=+G.pyS[i]||0;C.py.push({i,x,y,st:s===4?4:0,e:null,t:0,ut:-9});if(s!==4)C.py[i].c=cir(x,y-2,12,{py:i})});
 /* 성벽 궁수 */
 for(const x of [-340,-170,-90,90,170,340])C.ar.push({x:gx+x,y:gy-46,cd:rand(1,4),t:0,f:x<0?1:-1,an:'idle'});
 /* 벌판 소품 (공성추 길·출발점은 비움) */
 for(let i=0;i<70;i++){const h=hsd(i*97+G.sd,i*31-7),x=gx+((h%1800)-900),y=gy+60+((h>>>11)%1300);if(Math.abs(x-gx)<90&&y<gy+520)continue;if(Math.hypot(x-(G.sx||0),y-(G.sy||0))<160)continue;if(y<gy+360&&Math.abs(x-gx)<380)continue;const r=(h>>>3)%19,k='pp'+Math.floor(r/5)+(r%5);if(!Q36[k])continue;const p=add(k,x,y,{prop:1});cir(x,y-3,r<5?12:7)}
 C.pcs.sort((a,b)=>a.y-b.y);G.csA=0;if(G.csDuel===1)G.csChS=0;csGateSync();STC.clear()}
function csIn(x,y,m){const C=CSL;if(!C)return false;m=m||0;return x>C.x0-60-m&&x<C.x1+60+m&&y>C.tyT-80-m&&y<C.yB+40+m}
function csNear(x,y,R,o){const C=CSL;if(!C)return;for(let by=Math.floor((y-R)/40);by<=Math.floor((y+R)/40);by++)for(let bx=Math.floor((x-R)/40);bx<=Math.floor((x+R)/40);bx++){const a=C.cir.get(bx+','+by);if(!a)continue;for(const q of a){if(q.gt&&G.csGate)continue;if(q.dr&&G.csDoor===1)continue;if(q.pl&&q.pl.st>=2)continue;if(q.py!=null&&C.py[q.py].st===4)continue;o.push(q)}}}
function csGateSync(){const C=CSL;if(!C)return;C.gateP.k=G.csGate?'gate3':G.cs>=2&&C.ram.at?'gate2':C.ram.at?'gate1':'gate0';C.doorP.k=G.csDoor===1?'dr0':G.csDoor===2?'dr2':C.py.every(p=>p.st===4)?'dr2':'dr3';for(const p of C.pcs)if(p.thr){p.k=G.cs>=5?'':'th1';p.bk=G.cs>=5&&!(G.boss&&!G.boss.dead&&G.boss.seat)}}
/* 바닥: 벌판(끊김 없는 바닥) · 길 · 안뜰 · 왕좌의 방 */
function csGround(cx,cy){const C=CSL;if(!CG36.complete||!CG36.naturalWidth)return false;const S=256,R=Math.max(1,Math.min(2,typeof HD==='number'?HD:2)),P2=S*R;/* 벌판 한 장 = 세계 288, 원본 픽셀 그대로(세계 1 = 2px) */
 const get=(gx,gy)=>{const k=gx+','+gy+','+R;let c=C.gcc.get(k);if(c)return c;c=document.createElement('canvas');c.width=c.height=P2;const g=c.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.setTransform(R,0,0,R,0,0);const F=G36.field,wx=gx*S,wy=gy*S,T=288,ox=((wx%T)+T)%T,oy=((wy%T)+T)%T;
  for(let yy=-oy;yy<S;yy+=T)for(let xx=-ox;xx<S;xx+=T)g.drawImage(CG36,F[0],F[1],576,576,xx,yy,T,T);
  /* 성문까지 흙길: 가장자리가 부드러운 띠, 끝으로 갈수록 옅게 */
  const rx=C.gx-wx,rT=C.yB-wy,rB=C.yB+680-wy;if(rx>-70&&rx<S+70&&rB>0&&rT<S){const gr=g.createLinearGradient(rx-62,0,rx+62,0);gr.addColorStop(0,'rgba(46,34,24,0)');gr.addColorStop(.3,'rgba(46,34,24,.34)');gr.addColorStop(.5,'rgba(50,38,26,.42)');gr.addColorStop(.7,'rgba(46,34,24,.34)');gr.addColorStop(1,'rgba(46,34,24,0)');g.fillStyle=gr;
   for(let y=Math.max(0,rT);y<Math.min(S,rB);y+=8){const f=Math.min(1,(rB-y)/220);g.globalAlpha=f;g.fillRect(rx-62,y,124,Math.min(8,rB-y))}g.globalAlpha=1}
  /* 안뜰·왕좌의 방 돌바닥 */
  for(let ty=0;ty<4;ty++)for(let tx=0;tx<4;tx++){const X=wx+tx*64+32,Y=wy+ty*64+32,h=hsd(Math.floor(X/64)*13+7,Math.floor(Y/64)*7-3);let q=null;
   if(X>C.tx0-30&&X<C.tx1+30&&Y>C.tyT-40&&Y<C.yT)q=Math.abs(X-C.gx)<40&&Math.abs(Y-(C.tyT+190))<40?'tr4':Y<C.tyT+110?'tr5':'tr'+(h%4);
   else if(X>C.x0-30&&X<C.x1+30&&Y>C.yT-40&&Y<C.yB)q='cy'+[0,0,3,3,5,2,1,4][h%8];
   if(q){const t=G36[q];g.drawImage(CG36,t[0],t[1],t[2],t[3],tx*64,ty*64,64.3,64.3)}}
  C.gcc.set(k,c);if(C.gcc.size>40){const o=C.gcc.keys().next().value;C.gcc.get(o).width=0;C.gcc.delete(o)}return c};
 const x0=Math.floor(cx/S),y0=Math.floor(cy/S),x1=Math.floor((cx+VW)/S),y1=Math.floor((cy+VH)/S);for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++)lc.drawImage(get(x,y),x*S-cx,y*S-cy,S+.02,S+.02);return true}
/* 그리기 목록에 넣기 */
function csList(list){const C=CSL;if(!C||!G.cast)return;const vx=VW*.8+90,vy=VH*.8+120,OX=typeof CX==='number'&&isFinite(CX)?CX+VW/2:P.x,OY=typeof CY==='number'&&isFinite(CY)?CY+VH/2:P.y;for(const p of C.pcs){if(Math.abs(p.x-OX)>vx+80||Math.abs(p.y-OY)>vy)continue;list.push({isS:{cs36:p},y:p.flat?-1e9:p.y-4})}
 for(const a of C.ar)if(Math.abs(a.x-OX)<vx&&Math.abs(a.y-OY)<vy&&G.cs<3)list.push({isS:{cs36:{arc:a}},y:C.gy+2});
 for(const q of C.py)if(Math.abs(q.x-OX)<vx&&Math.abs(q.y-OY)<vy)list.push({isS:{cs36:{pyl:q}},y:q.y});
 if(Math.abs(C.ram.y-OY)<vy+40&&Math.abs(C.gx-OX)<vx&&G.cs<4)list.push({isS:{cs36:{ram:C.ram}},y:C.ram.y});
 for(const a of C.arw)list.push({isS:{cs36:{arw:a}},y:a.y+999});if(C.gth)list.push({isS:{cs36:{gth:C.gth}},y:C.gth.land?C.gth.ty-20:C.gth.y+999});
 if(G.cs<3)list.push({isS:{cs36:{bar:1}},y:C.gy+9});if(G.cs>=5)list.push({isS:{cs36:{dk5:1}},y:1e12});if(SAVE.lastMe&&!G.csLM&&G.cs<1)list.push({isS:{cs36:{lm:1}},y:C.gy+760});if(G.csLMt&&G.t-G.csLMt<1)list.push({isS:{cs36:{lmx:1}},y:C.gy+760});for(const k of SKL)if(k.cs36&&!k.dead)list.push({isS:{cs36:{rg:k}},y:k.y-2})}
function csAllSeal(list){if(!G)return;for(const q of G.portals||[])if(q.kind==='rift'&&q.to){const i=sealIdx(q.to);if(i>=0)list.push({isS:{cs36:{seal:q,i}},y:q.y+999})}}
function csDraw(o){const C=CSL;if(o.dk5){const a=LX(C.tx0-22),b=LX(C.tx1+22),t=LY(C.tyT-110),u=LY(C.yT+14);lc.save();lc.fillStyle='rgba(5,4,9,.97)';lc.fillRect(0,0,VW,Math.max(0,t));lc.fillRect(0,u,VW,VH);lc.fillRect(0,t,Math.max(0,a),u-t);lc.fillRect(b,t,VW,u-t);lc.restore();return}if(o.gth){const g=o.gth;if(g.t<0)return;qb36(g.land?'gk_wn5':'gk_wn4',g.x,g.y+(g.land?0:20),{rot:g.land?0:g.t*9,a:g.land?Math.min(1,(6-(G.t-g.lt))):1});return}if(o.rg){const k=o.rg;lc.save();lc.globalAlpha=.75;lc.strokeStyle='#9a80ff';lc.lineWidth=1;lc.beginPath();lc.ellipse(LX(k.x),LY(k.y+7),7,2.4,0,0,6.283);lc.stroke();lc.restore();return}if(o.lm){q36('pp24',C.gx+46,C.gy+760);if(Math.hypot(P.x-C.gx-46,P.y-C.gy-760)<70)q36('sl3',C.gx+46,C.gy+728,{s:.6,a:.5+.3*Math.sin(G.t*4)});return}if(o.lmx){q36('pp24',C.gx+46,C.gy+760,{a:1-(G.t-G.csLMt)});return}if(o.seal){const q=o.seal,b=Math.sin(G.t*3)*2;q36('sl'+o.i,q.x,q.y-40+b,{s:.9});return}
 if(o.arc){const a=o.arc,L=a.an==='sh'?6:4,fr=a.an==='sh'?Math.min(5,Math.floor(a.t/.12)):Math.floor(G.t*4+a.x)%4;q36((a.an==='sh'?'ar_fs':'ar_idle')+fr,a.x,a.y,{fl:a.f<0});return}
 if(o.arw){const a=o.arw;q36('fa'+(Math.floor(G.t*12)%3),a.x,a.y-a.z,{rot:Math.atan2(a.vy-a.vz,a.vx)});return}
 if(o.ram){const r=o.ram,mv=r.mv>0;let k;if(r.hit>0)k='rh'+(Math.floor(r.hit*10)%2);else if(r.at&&!G.csGate)k='rr'+(Math.floor(G.t*6)%6);else k='rp'+(mv?Math.floor(G.t*6)%5:0);q36(k,C.gx,r.y+(mv?Math.sin(G.t*12)*1.2:0));
  if(G.cs>=1&&!G.csGate){const w=40,X=LX(C.gx)-w/2,Y=LY(r.y-qh('rp0')-8);lc.fillStyle='rgba(0,0,0,.6)';lc.fillRect(X-1,Y-1,w+2,5);lc.fillStyle='#b48cff';lc.fillRect(X,Y,w*Math.min(1,G.csP||0),3)}return}
 if(o.bar){const C2=CSL;if(G.csGate){const k=G.t-(G.csGT||0);if(k<.9)q36('barx'+Math.min(5,Math.floor(k/.15)),C2.gx,C2.gy-2,{a:1})}else q36('bar'+(Math.floor(G.t*8)%6),C2.gx,C2.gy-2,{a:.55});return}
 if(o.pyl){const q=o.pyl;if(q.st===4){const k=G.t-q.ut;q36(k<.9?'pyx'+Math.min(5,Math.floor(k/.15)):'pyr',q.x,q.y);return}
  const k=q.st===0?'py0':q.st===1?'py'+(Math.floor(G.t*6)%6):q.st===2?(q.e&&q.e.flash>0?'pyh0':'pyc0'):'py0';q36(k,q.x,q.y,{a:q.st===0?.8:1});
  if(q.st<4&&!G.csDoor){const dx=C.gx-q.x,dy=(C.yT-20)-(q.y-50),L=Math.hypot(dx,dy),n=Math.max(1,Math.round(L/qw('pyb0'))),fr=Math.floor(G.t*8)%4;for(let i=0;i<n;i++){const t=(i+.5)/n;q36('pyb'+fr,q.x+dx*t,q.y-50+dy*t+qh('pyb0')/2,{rot:Math.atan2(dy,dx),a:.5,sx:L/n/qw('pyb0')})}}return}
 const p=o;if(p.pil){const ch=G.cs===5&&p.st<2&&G.boss&&!G.boss.dead&&G.boss.seat;if(p.st>=2){const k=G.t-p.ut;q36(k<.9?'plx'+Math.min(5,Math.floor(k/.15)):'pl3',p.x,p.y)}else{const r=p.e&&!p.e.dead?p.e.hp/p.e.max:p.hp/4;q36(r>.66?'pl0':r>.33?'pl1':'pl2',p.x,p.y)}if(ch){const b=G.boss,sx=p.x<b.x?-1:1,up=p.y<C.tyT+200,ex=b.x+sx*17,ey=b.y+(up?-29:-8),ax=p.x-sx*9,ay=p.y-30;qbChain(ax,ay,ex,ey);qb36('bk_ch5',ax-sx*2,ay+11,{s:.42,fl:sx>0})}return}
 if(p.thr){if(p.bk)qb36('bk_st5',p.x,p.y+6);else if(p.k)q36(p.k,p.x,p.y);return}if(p.brz){q36('br'+(G.cs>=5?(Math.floor(G.t*8+p.x)%4):0),p.x,p.y,{a:G.cs>=5?1:.85});return}
 q36(p.k,p.x,p.y)}
/* 몹 행동 (줄지어 선 군대, 봉인 기둥, 앉은 왕) */
function csAI(e,dt){if(e.rkW){e.mv=false;e.act=null;e.kx=e.ky=0;e.f=e.x<P.x?1:-1;if(e.hp<e.max){if(G.csDuel===1||e.rk>(G.csRk||0)+1)e.hp=e.max;else csWake(e.rk)}return true}
 if(e.csPy!=null){e.x=e.px0;e.y=e.py0;e.kx=e.ky=0;e.mv=false;e.act=null;if(e.csAn&&e.hp<=0)e.dead=true;return true}
 if(e.seat){const C=CSL;e.x=C.gx;e.y=C.tyT+70;e.kx=e.ky=0;e.mv=false;e.f=P.x<e.x?-1:1;e.sT=(e.sT||0)+dt;e.vT=(e.vT==null?2:e.vT)-dt;e.mT=(e.mT==null?5:e.mT)-dt;
  if(e.vT<=0){e.vT=2.6;const a=Math.atan2(P.y-6-(e.y-30),P.x-e.x);for(const o of [-.32,0,.32])EB.push({k:'pr11',an:'mArcher',x:e.x,y:e.y-18,vx:Math.cos(a+o)*120,vy:Math.sin(a+o)*120,r:4,dmg:e.dmg*.55,life:3.2,t:0,cs36:1});sfx('bow')}
  if(e.mT<=0){e.mT=7;let n=E.filter(o=>!o.dead&&o.minion).length;for(const s of [-1,1]){if(n>=4)break;const m=spawnE(Math.random()<.5?'mWraith':'ghoul',e.x+s*70,e.y+40);if(m){m.minion=1;m.spawnT=.6;m.noxp=1;n++}}sfx('summon')}
  if(!CSL.pl.some(p=>p.st<2)){e.seat=0;csGateSync();addShake(5,.5);sfx('boss');TX.push({x:e.x,y:e.y-e.h-14,v:'사슬이 끊겼다 · 왕이 일어선다',t:0,col:'#d8b0ff',crit:true});rlEv('사슬 넷 끊음 '+Math.round(G.t-(G.csT3||G.t))+'초');G.csT4=G.t}return true}
 return false}
function csWake(rk){let n=0,el=0,fr=nCap()-nCnt();const L=E.filter(e=>!e.dead&&e.rk===rk&&e.rkW).sort((a,b)=>Math.hypot(a.x-P.x,a.y-P.y)-Math.hypot(b.x-P.x,b.y-P.y));for(const e of L){const isE=e.d.elite||e.elite;if(isE?elCnt()+el>=2:fr<=0)continue;e.rkW=0;e.spawnT=0;e.ag=1;if(isE)el++;else fr--;n++}if(n&&!(G.csHorn>G.t)){G.csHorn=G.t+3;snd('bossC',.55);addShake(2,.3)}}
/* 진행 */
const CSR=[{n:'보병',rows:[[16,['ghoul','mSquire']],[16,['ghoul','mDig']]]},{n:'방패와 궁수',rows:[[14,['bshield']],[12,['archer']]]},{n:'기사',rows:[[12,['mSquire','fsoldier']],[12,['fsoldier','mSquire']]]},{n:'정예',rows:[[6,['gknight','iknight','cguard','rshield','yeti','fgolem']],[10,['mXbow','fmage']]]}];
const CSRY=[330,250,172,96];
function csArmy(){const C=CSL;G.csA=1;let id=0;CSR.forEach((R,ri)=>{if(ri<(G.csRk||0))return;R.rows.forEach(([n,T],j)=>{for(let i=0;i<n;i++){const tp=T.map(t=>ED[t]?t:null).filter(Boolean)[i%T.length]||'ghoul',x=C.gx-138+276*(n>1?i/(n-1):.5)+(j%2?9:0),y=C.gy+CSRY[ri]+j*18;G.elX=1;const e=spawnE(tp,x,y);G.elX=0;if(!e)continue;e.rk=ri+1;e.rkW=1;e.cs36=1;e.spawnT=0;e.og='f';e.xpm=(e.xpm||1)*1.7;e.f=1;e.hp=e.max=e.max*(1+.12*ri);e.dmg*=1+.06*ri;if(ED[tp].elite)e.hp=e.max=e.max*1.15}})})}
function csArmyLeft(){const o=[0,0,0,0,0];for(const e of E)if(!e.dead&&e.rk)o[e.rk]++;return o}
function csTick(dt){if(!G||G.test)return;csLootTick();if(G.cast&&CSL){csBossTick(dt);csGthTick(dt)}if(G.csCam){G.csCam.t+=dt;if(G.csCam.t>=G.csCam.d){csCamEnd(G.csCam);G.csCam=null}}if(G.cast&&CSL)csLMTick();if(!G.cast){csRift2(dt);return}if(!CSL){if(G.csx==null&&G.sx!=null)csInit();else if(G.csx!=null)csSync()}const C=CSL;if(!C)return;
 if(P.hp<(G.csHp0==null?P.hp:G.csHp0))G.csHurt=(G.csHurt||0)+(G.csHp0-P.hp);G.csHp0=P.hp;
 if(DU&&!DU.cs36&&DU.st!=='on')DU=null;try{DMGN.army36='💀 내 군대'}catch(_){}
 /* 갇히지 않게 */
 const inC=P.x>C.x0-14&&P.x<C.x1+14&&P.y>C.tyT-30&&P.y<C.yB-4;
 if(inC&&!G.csGate){P.y=C.yB+18;P.x=clamp(P.x,C.x0-30,C.x1+30)}
 if(G.cs>=5){P.x=clamp(P.x,C.tx0+16,C.tx1-16);P.y=clamp(P.y,C.tyT+40,C.yT-22)}
 else if(P.y<C.yT-4&&Math.abs(P.x-C.gx)<C.tx1-C.gx&&G.csDoor!==1&&G.csGate){P.y=C.yT+14}
 /* 1단계: 35%에 성 발견 → 군대 */
 if(G.cs===0&&G.mt>=210&&!(G.boss&&!G.boss.dead)){G.cs=1;G.csT0=G.t;G.csH0=G.csHurt||0;for(const e of E)if(!e.dead&&!e.d.boss&&!e.camp){e.fleeB=1;e.fleeT=0}for(const id in PKS){for(const o of E)if(o.pk===+id&&!o.dead)silentRemove(o);delete PKS[id]}csArmy();G.csDuel=1;for(const e of E)if(!e.dead&&!e.rk&&!e.d.boss)silentRemove(e);P.x=C.gx;P.y=C.gy+505;P.kx=P.ky=0;G.csCam={t:0,x0:P.x,y0:P.y,x1:C.gx,y1:C.gy+250,d:5.2,zm:.55};P.inv=Math.max(P.inv,4);addShake(5,.8);snd('bossC',.7);toast('🏰 검은 왕성<br><small>성 앞에 군대가 늘어서 있다</small>',3000);rlEv('검은 왕성 발견 Lv'+P.lv)}
 if(G.cs===1&&!G.csA)csArmy();if(G.cs===1)csDuelTick();if(G.cs>=1)csArmyTick(dt);
 if(G.cs===1){const L=csArmyLeft();let tot=0,left=0;CSR.forEach((R,ri)=>{const n=R.rows.reduce((a,r)=>a+r[0],0);tot+=n;left+=ri<(G.csRk||0)?0:L[ri+1]});
  while((G.csRk||0)<4&&L[(G.csRk||0)+1]===0){G.csRk=(G.csRk||0)+1;rlEv(CSR[G.csRk-1].n+' 열 돌파');csArmyFill(2)}
  const fr=1-left/tot;G.mt=Math.max(G.mt,210+89.5*fr);G.csP=fr;
  const rk=(G.csRk||0)+1;if(rk<=4){let nW=0,n=0,near=false;if(G.csDuel===1){near=false}else for(const e of E)if(!e.dead&&e.rk===rk){n++;if(e.rkW){nW++;if(!near&&Math.abs(e.x-P.x)<90&&Math.abs(e.y-P.y)<70)near=true}}
   if(nW&&(G.csDuel!==1||rk>1)&&(near||nW<n||(rk>1&&L[rk-1]===0&&G.t-(G.csRT||0)>1.5)||(rk===1&&G.csDuel===2)))csWake(rk);if(nW===n&&n&&rk>1&&L[rk-1]===0&&!G.csRT)G.csRT=G.t}

  if((G.csRk||0)>=4){G.cs=2;G.mt=300;rlEv('군대 돌파 '+Math.round(G.t-G.csT0)+'초 · 받은 피해 '+Math.round((G.csHurt||0)-G.csH0));G.csT1=G.t;G.csH1=G.csHurt||0}}
 /* 공성추 */
 const R=C.ram,ty=C.gy+640-(640-34)*Math.min(1,G.cs>=2?1:G.csP||0);R.mv=0;if(R.y>ty+1){R.y=Math.max(ty,R.y-dt*22);R.mv=1}if(R.y<C.gy+36){R.y=C.gy+36}R.at=R.y<=C.gy+37;if(R.hit>0)R.hit-=dt;
 /* 2단계: 성문 앞 수문장 */
 if(G.cs===2&&!G.b1){G.b1=true;G.boss=spawnE('fhero',C.gx,C.gy+70);if(G.boss){G.boss.csArt='gk';G.boss.cs36=1;G.boss.h=52;G.boss.hp=G.boss.max=G.boss.max*.85;G.boss.d=Object.assign({},G.boss.d,{name:'문지기'})}bossClear(G.boss);toast('⚠️ 문지기',2600);sfx('boss')}
 if(G.cs===2&&G.b1k&&R.at&&!G.csGate){G.csGW=(G.csGW||0)+dt;if(G.csGW>1.2){G.csGate=1;G.cs=3;G.csGT=G.t;addShake(7,.8);sfx('boom');G.flash=Math.max(G.flash||0,.5);toast('🏰 성문이 무너졌다!<br><small>봉인 기둥 셋을 부수면 왕좌의 방이 열린다</small>',3200);rlEv('성문 돌파 '+Math.round(G.t-(G.csT1||G.t))+'초 · 받은 피해 '+Math.round((G.csHurt||0)-(G.csH1||0)));G.csT2=G.t;G.csH2=G.csHurt||0}}
 /* 성벽 궁수 */
 if(G.cs<3)for(const a of C.ar){a.t+=dt;if(a.an==='sh'&&a.t>.75){a.an='idle'}a.cd-=dt;if(a.cd>0)continue;const toR=R.y<C.gy+300&&!R.at,toP=P.y<C.gy+130&&Math.abs(P.x-a.x)<160&&!P.dead;if(!toR&&!toP){a.cd=1;continue}a.cd=rand(3.5,5.5);a.an='sh';a.t=0;a.f=(toP?P.x:C.gx)<a.x?-1:1;const tx=toP?P.x+rand(-8,8):C.gx+rand(-14,14),ty2=toP?P.y:R.y-20;
  setTimeout(()=>{if(!CSL||G.over)return;const d=Math.hypot(tx-a.x,ty2-a.y),T=Math.max(.6,d/170);C.arw.push({x:a.x+a.f*8,y:a.y-20,z:0,vx:(tx-a.x)/T,vy:(ty2-a.y+20)/T,vz:0,t:0,T,tx,ty:ty2,toP});if(toP)warnC(tx,ty2,14,T,'#ff3030')},450)}
 for(const w of C.arw){w.t+=dt;w.x+=w.vx*dt;w.y+=w.vy*dt;if(w.t>=w.T){w.dn=1;if(w.toP){if(Math.hypot(P.x-w.tx,(P.y-w.ty)*1.3)<16)hurtP(8+G.mt*.06,false,null)}else{R.hit=.3;G.csP=Math.max(0,(G.csP||0)-.004)}part(w.x,w.y,'#ff9040',5,30,.3)}}if(C.arw.length)C.arw=C.arw.filter(w=>!w.dn);
 /* 3단계: 안뜰과 봉인 기둥 */
 if(G.cs>=3&&!G.csIn&&P.y<C.yB-70&&P.x>C.x0&&P.x<C.x1){G.csIn=1;for(const e of E)if(!e.dead&&!e.d.boss&&e.y>C.yB+10)silentRemove(e);rlEv('안뜰 입장')}
 if(G.cs===5){for(const b of EB)if(b.life>0)for(const p of C.pl)if(p.st<2&&Math.abs(b.x-p.x)<9&&b.y<p.y+4&&b.y>p.y-40){b.life=0;part(b.x,b.y,'#c8a8ff',3,20,.2);break}if(G.boss&&G.boss.dead&&G.boss.cs36&&!G.csKL){G.csKL=1;const b=G.boss;TX.push({x:b.x,y:b.y-b.h-10,v:'…이제, 네가 앉을 차례다.',t:-1.2,col:'#e8d8ff',crit:true});try{say(b,'…이제, 네가 앉을 차례다.','boss',3.5,1)}catch(_){}rlEv('묶인 왕 '+Math.round(G.t-(G.csT4||G.csT3||G.t))+'초')}}
 if(G.cs===5)for(const p of C.pl)if(p.e&&p.e.dead&&p.st<2){p.st=2;p.ut=G.t;addShake(3,.3);sfx('k_spark');TX.push({x:p.x,y:p.y-60,v:'사슬이 끊겼다',t:0,col:'#d8b0ff'})}
 if(G.cs>=3&&G.cs<5){if(G.mt>600)G.mt=600;const av=(G.mt>=330)+(G.mt>=400)+(G.mt>=470);let used=C.py.filter(q=>q.st>0).length;
  for(const q of C.py){const d=Math.hypot(P.x-q.x,P.y-q.y);
   if(q.st===0&&d<110){if(used<av){used++;q.st=1;q.t=G.t;csPyWake(q);snd('bossC',.5)}else if(!(q.msg>G.t)){q.msg=G.t+8;TX.push({x:q.x,y:q.y-80,v:'봉인이 아직 단단하다',t:0,col:'#c8a8ff'})}}
   if(q.st===1&&!E.some(e=>!e.dead&&e.pyG===q.i)){q.st=2;if(q.e){q.e.shT=0}TX.push({x:q.x,y:q.y-80,v:'봉인 기둥이 드러났다',t:0,col:'#d8b0ff',crit:true})}
   if(q.st===2&&(!q.e||q.e.dead)){q.st=4;q.ut=G.t;G.pyS=C.py.map(o=>o.st===4?4:0).join('');addShake(5,.5);sfx('boom');G.mt=Math.min(600,G.mt+12);rlEv('봉인 기둥 '+C.py.filter(o=>o.st===4).length+'/3');saveRun&&setTimeout(()=>{try{saveRun()}catch(_){}},300)}}
  for(const p of C.pl)if(p.e&&p.e.dead&&p.st<2){p.st=2;p.ut=G.t;addShake(3,.3);sfx('k_spark');TX.push({x:p.x,y:p.y-60,v:'사슬이 끊겼다',t:0,col:'#d8b0ff'})}if(!G.csDoor&&C.py.every(q=>q.st===4)&&G.mt>=600){G.csDoor=1;sfx('evo');toast('🚪 왕좌의 방 문이 열렸다',2600)}
  if(G.csDoor===1&&P.y<C.yT-20&&Math.abs(P.x-C.gx)<40)csThrone()}
 csGateSync()}
function csPyWake(q){const C=CSL;const e=spawnE('bshield',q.x,q.y);if(e){Object.assign(e,{csPy:q.i,cs36:1,px0:q.x,py0:q.y,noxp:1,shT:999,spawnT:0});e.hp=e.max=Math.max(1500,skBase()*90);e.d=Object.assign({},e.d,{name:'봉인 기둥',stat:1});e.csDraw=1;q.e=e}
 const fr=['gknight','iknight','rshield','cguard'].filter(t=>ED[t]),bk=['mXbow','fmage','archer'].filter(t=>ED[t]);const L=[fr[q.i%fr.length],bk[q.i%bk.length]];
 const last=C.py.filter(o=>o.st===4).length===2;L.forEach((t,i)=>{const m=spawnE(t,q.x+(i?-36:36),q.y+(i?-20:26));if(!m)return;m.pyG=q.i;m.spawnT=.5;if(!ED[t].elite){m.elite=1;m.hp*=1.8;m.max=m.hp;m.dmg*=1.6;m.xpm=(m.xpm||1)*3}});
 if(last){G.elX=1;const cp=spawnE(FGR.grave&&FGR.grave.cap||'gknight',q.x,q.y+40);G.elX=0;if(cp){cp.pyG=q.i;cp.spawnT=.6;cp.hp*=1.4;cp.max=cp.hp;TX.push({x:q.x,y:q.y-90,v:'봉인의 대장',t:0,col:'#ffb060',crit:true})}}
 TX.push({x:q.x,y:q.y-80,v:'봉인의 수호자가 깨어난다',t:0,col:'#ffb060'})}
function csThrone(){const C=CSL;G.cs=5;for(const k of SKL)if(k.cs36){k.dead=1;part(k.x,k.y,'#a890ff',6,30,.3)}G.csDoor=2;G.b2=true;for(const e of E)if(!e.dead&&!e.d.boss)silentRemove(e);EB=[];G.boss=spawnE('fking',C.gx,C.tyT+70);if(G.boss){G.boss.seat=1;G.boss.cs36=1;G.boss.csArt='bk';G.boss.h=42;G.boss.r*=.85;G.boss.hp=G.boss.max=G.boss.max*.6;G.boss.d=Object.assign({},G.boss.d,{name:'묶인 왕'});bossClear(G.boss)}for(const p of C.pl){if(p.st>=2)continue;const a=spawnE('bshield',p.x,p.y);if(a){Object.assign(a,{csAn:p,cs36:1,csPy:-1,px0:p.x,py0:p.y,noxp:1,spawnT:0,csDraw:1});a.hp=a.max=Math.max(500,skBase()*22);a.d=Object.assign({},a.d,{name:'왕좌의 사슬',stat:1});p.e=a}}P.y=Math.min(P.y,C.yT-40);addShake(4,.4);sfx('boss');toast('👑 묶인 왕',2600);rlEv('왕좌의 방 입장 · 안뜰 '+Math.round(G.t-(G.csT2||G.t))+'초 · 받은 피해 '+Math.round((G.csHurt||0)-(G.csH2||0)));G.csT3=G.t;G.csH3=G.csHurt||0}
function csEvents(dt){G.dusk=false;G.night=false}
function csSpawnOk(){if(!G.cast)return true;return G.cs===0||(G.cs>=3&&G.cs<5)}
function csRing(){const C=CSL;if(!C||!G.csIn)return null;for(let t=0;t<14;t++){const x=rand(C.x0+40,C.x1-40),y=rand(C.yT+40,C.yB-80);if(Math.hypot(x-P.x,y-P.y)>VW*.6&&!onScreen(x,y,10))return{x,y}}return{x:rand(C.x0+40,C.x1-40),y:C.yT+50}}
function csCamEnd(c){if(c)c.zd=2}
function csCam(dt){const c=G&&G.csCam;if(!c)return null;if(c.skip&&c.t<c.d-.6)c.t=c.d-.6;const k=c.t/c.d;if(k>=1){csCamEnd(c);G.csCam=null;return null}if(c.zm){if(!c.zd){c.zd=1;c.z0=ZOOM;ZOOM=c.zm;resize()}if(c.skip&&c.t<c.d-.05)c.t=c.d-.05;P.inv=Math.max(P.inv,.3);return{x:c.x1,y:c.y1}}const u=k<.3?k/.3:k>.7?(1-k)/.3:1,e=u*u*(3-2*u);P.inv=Math.max(P.inv,.3);return{x:P.x+(c.x1-P.x)*e,y:P.y+(c.y1-P.y)*e}}
document.addEventListener('pointerdown',()=>{if(G&&G.csCam)G.csCam.skip=1},true);
/* 두 번째 균열: 중간 보스 뒤 55~70%, 인장 없는 맵으로 */
function csRift2(dt){if(G.cast||!G.b1k||G.rift2Done)return;if(G.rift2At==null)G.rift2At=rand(330,420);if(G.mt<G.rift2At||G.mt>=590)return;if((G.boss&&!G.boss.dead)||DU||HPV||G.hd||G.suck||G.riftReq||(typeof evAct==='function'&&evAct()))return;const S=seals(),oth=SEALM.map(a=>a[0]).filter(m=>m!==G.map),miss=oth.filter(m=>!S[m]);G.rift2Done=1;G.riftTo=(miss.length?miss:oth)[Math.random()*(miss.length||oth.length)|0];G.riftReq=1}
function csStartMap(){if(sealN()>=SEALNEED){CAST0=1;return 'grave'}if(!(SAVE.mapClr&&SAVE.mapClr.prairie)&&!(SAVE.runs>2))return SAVE.mapLast='prairie';const S=seals();let L=SEALM.map(a=>a[0]).filter(m=>!S[m]);if(L.length>1)L=L.filter(m=>m!==SAVE.mapLast);if(!L.length)L=SEALM.map(a=>a[0]).filter(m=>m!==SAVE.mapLast);const m=L[Math.random()*L.length|0];SAVE.mapLast=m;return m}
function csWinSeal(){if(G&&G.csTest)return;const S=seals();if(G.cast){delete SAVE.lastMe;SAVE.castW=(SAVE.castW||0)+1;SAVE.seal={};SAVE.sealBrk=1;csWin()}else if(sealIdx(G.map)>=0)S[G.map]=1}
function csWin(){/* 2부(왕좌·저주·제 N대 왕)가 들어갈 자리 */}
/* 시험베기장 → 검은 왕성 단계별 시작 (인장 없어도 됨). 시험 판이라 끝나면 저장을 시작 전으로 되돌림: 인장·기록·보상·지난번의 나 그대로 */
function csTestRestore(){let sn=null;try{sn=localStorage.getItem('csTestSnap')}catch(_){}if(!sn)return;try{const o=JSON.parse(sn);for(const k of Object.keys(SAVE))delete SAVE[k];Object.assign(SAVE,o)}catch(_){}try{localStorage.removeItem('csTestSnap')}catch(_){}try{clearRun()}catch(_){}save()}
function csJump(st){const keep=(G&&G.test&&P&&P.subs)?Object.assign({},P.subs):null;try{const b=$('testExit');if(b)b.click()}catch(_){}setTimeout(()=>{csTestRestore();try{localStorage.setItem('csTestSnap',JSON.stringify(SAVE))}catch(_){}window.__csJ=1;START0='grave';CAST0=1;try{startRun()}finally{window.__csJ=0}START0=null;if(!CSL)csInit();G.csTest=1;const C=CSL;
 const lv=[11,0,16,20,0,26][st],L=[2,0,3,3,0,4][st];P.lv=Math.max(P.lv,lv);P.xpN=xpNeed(P.lv);
 const picked=keep&&Object.keys(keep).some(k=>keep[k]>0);P.subs=Object.assign({},P.subs,picked?keep:{atkp:3,aspd2:3,hpp:3,armr:2,area:1,dpull:L,roar:L,cspear:L,grasp:L});recalc();P.hp=P.maxhp;G.lvQ=G.lvS=0;
 if(st===0){G.mt=200;G.pt=200;P.x=C.gx;P.y=C.gy+700}
 if(st===2){G.mt=300;G.pt=300;G.cs=2;G.csRk=4;G.csDuel=2;G.csP=1;C.ram.y=C.gy+40;P.x=C.gx+30;P.y=C.gy+210}
 if(st>=3){G.mt=300;G.cs=3;G.b1=G.b1k=true;G.csGate=1;G.csP=1;G.csIn=1;G.csRk=4;G.csDuel=2;C.ram.y=C.gy+36;P.x=C.gx;P.y=C.yB-90}
 if(st>=5){G.mt=600;G.pyS='444';for(const q of C.py){q.st=4;q.ut=-9}G.csDoor=1;P.y=C.yT+40}
 for(const e of E)if(!e.dead)silentRemove(e);csGateSync()},120)}
/* 안식처: 인장 줄 · 셋이면 붉은 하늘 + 뿔나팔 */
function csTitle(){if(state!=='title')return;const n=sealN(),S=seals();const old=document.getElementById('csSeals');if(old)old.remove();const el=$('fieldBtn');if(el){el.innerHTML='';el.style.cssText='display:flex;align-items:center;justify-content:center;gap:8px;cursor:default;background:#1a1426';
  const draw=(k,lit)=>{const q=Q36[k],c=document.createElement('canvas');c.width=c.height=72;c.style.cssText='width:36px;height:36px'+(lit?';filter:drop-shadow(0 0 5px rgba(255,210,120,.85))':';opacity:.55');const g=c.getContext('2d');const f=()=>{if(!q)return;const s=68/Math.max(q[2],q[3]);g.imageSmoothingEnabled=true;g.drawImage(SG36,q[0],q[1],q[2],q[3],(72-q[2]*s)/2,(72-q[3]*s)/2,q[2]*s,q[3]*s)};if(SG36.complete&&SG36.naturalWidth)f();else SG36.addEventListener('load',f,{once:true});el.appendChild(c)};
  for(const [m,i] of SEALM)draw((S[m]?'sl':'su')+i,!!S[m])}
 const sb=$('startBtn');if(sb&&!sb.disabled)sb.textContent=n>=SEALNEED?'🏰 검은 왕성으로':'⚔️ 사냥 출발';
 let sky=document.getElementById('csSky');if(n>=SEALNEED){if(!sky){sky=document.createElement('div');sky.id='csSky';sky.style.cssText='position:fixed;inset:0;pointer-events:none;z-index:1;background:radial-gradient(ellipse at 50% 0%,rgba(170,20,20,.55),rgba(90,0,0,.25) 45%,rgba(0,0,0,0) 75%);mix-blend-mode:screen';document.body.appendChild(sky)}sky.style.display='block';if(!(window._csHorn>performance.now()-60000)){window._csHorn=performance.now();setTimeout(()=>snd('bossC',.6),400)}}else if(sky)sky.style.display='none'}
const _csHide=()=>{const a=document.getElementById('csSeals'),b=document.getElementById('csSky');if(state!=='title'){if(a)a.style.display='none';if(b)b.style.display='none'}};setInterval(_csHide,500);

/* 적장 일기토 (맹장 일기토를 그대로 씀 · 기록·보상·이벤트 횟수에는 안 셈) */
function csDuelTick(){const C=CSL;if(G.csDuel===1&&(!G.csCam||G.csCam.t>1.6)&&!(G.csCh&&!G.csCh.dead)&&!G.csChS){G.csChS=1;const t=ED.sKnight?'sKnight':'gknight';G.elX=1;const e=spawnE(t,C.gx,C.gy+CSRY[0]+40);G.elX=0;if(e){e.csCh=1;e.spawnT=.8;e.noxp=0;e.hp=e.max=Math.max(2500,Math.min(7000,skBase()*150))*SVe('ehp')/100;e.dmg*=1.1;G.csCh=e;toast('⚔️ 적장이 앞으로 나선다<br><small>일대일 · 다른 병사들은 지켜본다</small>',2600);snd('bossC',.5);rlEv('적장 등장')}}
 if(G.csDuel===1&&G.csChS&&(!G.csCh||G.csCh.dead)){G.csDuel=2;const x=G.csCh?G.csCh.x:C.gx,y=G.csCh?G.csCh.y:C.gy+400;csArmyFill(1,x,y);toast('⚔️ <b>적장을 쓰러뜨렸다!</b><br><small>성난 군대가 몰려온다 · 적장이 내 군대로 일어선다</small>',3000);snd('bossC',.65);addShake(3,.4);rlEv('적장 일기토 '+Math.round(G.t-(G.csChT||G.t))+'초')}
 if(G.csDuel===1&&G.csCh&&!G.csChT&&G.csCh.spawnT<=0)G.csChT=G.t}
/* 내 군대: 쓰러진 적이 해골로 일어나 뒤에 선다 (최대 6, 약하게 싸움, 성문 앞에서는 공성추를 밈) */
function csArmyN(){return SKL.filter(k=>k.cs36&&!k.dead).length}
function csArmyFill(n,x,y){if(G.cs>=5)return;for(let i=0;i<n&&csArmyN()<6;i++){const a=Math.random()*6.283,X=x!=null?x:P.x+Math.cos(a)*22,Y=y!=null?y:P.y+14+Math.sin(a)*10;SKL.push({x:X,y:Y,t:0,life:1e9,rise:.6,cd:.4,f:P.f,at:9,mv:false,mage:false,sh:0,cs36:1,dm:1.1});part(X,Y,'#a890ff',8,30,.4)}G.csAN=csArmyN();if(n)TX.push({x:P.x,y:P.y-36,v:'💀 내 군대 +'+n,t:0,col:'#b8a0ff'})}
function csArmyTick(dt){if(G.cs>=5)return;if(G.csAN&&csArmyN()<Math.min(6,G.csAN)&&G.csRk>=4&&!(G.csAF>G.t)){G.csAF=G.t+20;csArmyFill(1)}}
function csSkel(k,dt){const C=CSL;if(!C||!G.cast)return false;if(G.cs===2&&!G.csGate){const i=SKL.filter(o=>o.cs36&&!o.dead).indexOf(k),tx=C.gx+(i%3-1)*16,ty=C.ram.y+12+Math.floor(i/3)*10;const dx=tx-k.x,dy=ty-k.y,d=Math.hypot(dx,dy);if(d>2){k.x+=dx/d*Math.min(d,60*dt);k.y+=dy/d*Math.min(d,60*dt);k.mv=true;k.f=dx<0?-1:1}else{k.mv=false;k.f=1}return true}return false}
/* 지난번의 나: 왕성에서 쓰러지면 그 판의 주력 스킬을 다음 왕성 길가의 시체에 남김 */
function csDeath(){if(G&&G.csTest)return;try{if(!G||G.test||!G.cast)return;let b=null,bv=0;for(const k in DMG){const S=SK[k];if(!S||S.off||S.t==='s'||k==='bwall'||k==='landslide'||!(P.subs[k]>0))continue;if(DMG[k]>bv){bv=DMG[k];b=k}}if(b){SAVE.lastMe={sk:b};save()}}catch(_){}}
function csLMok(id){const S=SK[id];if(!S||S.off)return false;const l=P.subs[id]||0;if(l>=5||l>=skCap(id))return false;if(l===0){if(famBlk(id))return false;let na=0,nb=0;for(const k in P.subs){if(!SK[k]||(P.free&&P.free[k]))continue;if(SK[k].t==='a')na++;else if(SK[k].t==='b'&&k!=='bwall'&&k!=='landslide')nb++}if(S.t==='a'&&na>=6||S.t==='b'&&nb>=4)return false}return true}
function csLMTick(){const C=CSL;if(!C||!SAVE.lastMe||G.csLM||G.cs>=1)return;const x=C.gx+46,y=C.gy+760;if(Math.hypot(P.x-x,P.y-y)<22){G.csLM=1;const id=SAVE.lastMe.sk;delete SAVE.lastMe;save();G.csLMt=G.t;if(csLMok(id)){P.subs[id]=(P.subs[id]||0)+1;try{famSet()}catch(_){}recalc();try{updSkillBtns()}catch(_){}toast(`${SK[id].i} <b>${SK[id].n}</b> +1<br><small>지난번의 내가 남긴 힘</small>`,2800);rlEv('지난번의 나: '+SK[id].n)}else{G.lvQ=(G.lvQ||0)+1;toast('지난번의 내가 남긴 힘<br><small>스킬 선택 +1</small>',2600);rlEv('지난번의 나: 스킬 선택')}sfx('evo');part(x,y,'#a890ff',14,40,.6)}}

/* 보스 그림: 문지기(gk) · 묶인 왕(bk). 행동은 임시 보스(몰락한 영웅·망자의 왕) 그대로, 그림만 바꿈 */
/* 사슬: 가운데 기준, 한 칸 길이에 맞춰 줄이기만 (키우지 않음) */
function qbChain(x0,y0,x1,y1){const q=QB36.bk_ch0;if(!q||!BS36.naturalWidth)return;const sc=(q[6]||1)/3*.5,cl=q[2]*sc,ht=q[3]*sc,dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy),n=Math.max(1,Math.ceil(L/cl)),w=L/n;lc.save();lc.translate(LX(x0),LY(y0));lc.rotate(Math.atan2(dy,dx));for(let i=0;i<n;i++)lc.drawImage(BS36,q[0],q[1],q[2],q[3],i*w,-ht/2,w+.5,ht);lc.restore()}
function csDrawB(e){const A=e.csArt||(e.d.rkArt?'rk':''),X=e.x,Y=e.y+e.h*.42,fl=(e.f||1)<0,fla=e.flash>0?.5:0;let k;
 if(e.dead){if(e.dT==null)e.dT=G.t;const i=Math.min(5,Math.floor((G.t-e.dT)/.16));return qb36(A+'_dt'+i,X,Y,{fl})}
 if(A==='rk'){if(e.cs==='slam'){const t=e.at||0;k='rk_sl'+Math.min(5,Math.floor(t<1?t*4:4+(t-1)/.45))}else if(e.cs==='swp'){const t=e.at||0;k='rk_sw'+Math.min(5,Math.floor(t<.9?t/.9*3:3+(t-.9)/.25))}else if(e.rmMv)k='rk_wk'+(Math.floor(G.t*8)%6);else k='rk_id'+(Math.floor(G.t*5)%4);return qb36(k,X,Y,{fl,fla})}
 if(A==='gk'){const half=e.hp<e.max*.5;if(e.thrT!=null&&G.t-e.thrT<.9)k='gk_th'+Math.min(5,Math.floor((G.t-e.thrT)/.15));else if(e.act){const r=half?'fz':(/2|4/.test(e.act)?'sw':'sl');k='gk_'+r+Math.min(5,Math.floor(Math.min(.999,(e.at||0)/(e.ad||1))*6))}else if(e.mv)k=half?'gk_wn'+(Math.floor(G.t*8)%4):'gk_wk'+(Math.floor(G.t*8)%6);else k=fla?'gk_id'+(4+(Math.floor(G.t*10)%2)):'gk_id'+(Math.floor(G.t*5)%4)}
 else{if(e.seat){const cmd=e.mT!=null&&e.mT>6.2;k='bk_st'+(cmd?2+(Math.floor(G.t*4)%2):Math.floor(G.t*2)%2);return qb36(k,X,Y,{fla})}
  if(e.brT!=null&&G.t-e.brT<.95)k='bk_br'+Math.min(5,Math.floor((G.t-e.brT)/.16));else if(e.act){const r=/2|4/.test(e.act)?'sb':'sl';k='bk_'+r+Math.min(5,Math.floor(Math.min(.999,(e.at||0)/(e.ad||1))*6))}else if(e.mv)k='bk_wk'+(Math.floor(G.t*8)%6);else k=fla?'bk_id'+(4+(Math.floor(G.t*10)%2)):'bk_id'+(Math.floor(G.t*5)%4)}
 return qb36(k,X,Y,{fl,fla})}
function csBossTick(dt){const C=CSL,b=G.boss;if(!b||b.dead||!b.csArt)return;
 if(b.csArt==='gk'){if(b.hp<b.max*.5&&!b.thrown){b.thrown=1;b.thrT=G.t;const tx=P.x,ty=P.y;warnC(tx,ty,24,1.25,'#ff3030');C.gth={x:b.x+b.f*20,y:b.y-30,x0:b.x+b.f*20,y0:b.y-30,tx,ty,t:-.5,T:.75};TX.push({x:b.x,y:b.y-b.h-10,v:'문짝을 던진다!',t:0,col:'#ffb060',crit:true})}
  if(b.hp<b.max*.5&&b.act)b.at+=dt*.35}
 if(b.csArt==='bk'&&!b.seat&&b.brT==null){b.brT=G.t}}
function csGthTick(dt){const C=CSL,g=C&&C.gth;if(!g)return;g.t+=dt;if(g.t<0)return;const k=Math.min(1,g.t/g.T);g.x=g.x0+(g.tx-g.x0)*k;g.y=g.y0+(g.ty-g.y0)*k-Math.sin(k*3.14)*50;if(k>=1&&!g.land){g.land=1;g.lt=G.t;addShake(5,.4);sfx('boom');if(Math.hypot(P.x-g.tx,(P.y-g.ty)*1.3)<26&&G.boss)hurtP(G.boss.dmg*1.6,false,G.boss)}if(g.land&&G.t-g.lt>6)C.gth=null}
/* 사냥 준비: 펫은 이름 없이 그림만 (누르면 그 펫 창, 늑대는 창 없음) */
function petRowR(){const pb=$('pikaBtn');if(!pb)return;for(const id of ['pikaBtn','wolfBtn','tgBtn']){const b=$(id);if(b)b.style.display='none'}let r=$('petRow');if(!r){r=document.createElement('div');r.id='petRow';r.style.cssText='display:flex;gap:10px;justify-content:center;margin:6px 0';pb.parentNode.insertBefore(r,pb)}r.innerHTML='';const L=[];if(SAVE.pika)L.push(['pika',()=>pikaPanel()]);if(SAVE.wolf)L.push(['swPup',null]);if(SAVE.togepi)L.push(['tg',()=>tgPanel()]);r.style.display=L.length?'flex':'none';
 for(const [k,f] of L){const c=document.createElement('canvas');c.width=c.height=96;c.style.cssText='width:64px;height:64px;image-rendering:pixelated;background:#241c2c;border:2px solid #000;border-radius:10px;flex:none'+(f?';cursor:pointer':'');
  if(k==='tg'){const g=c.getContext('2d');const draw=()=>{const I=tgImg();if(!I){setTimeout(draw,200);return}g.imageSmoothingEnabled=false;const s=Math.min(84/TGW,84/TGH);g.clearRect(0,0,96,96);g.drawImage(I,0,0,TGW,TGH,(96-TGW*s)/2,92-TGH*s,TGW*s,TGH*s)};draw()}else{try{const t=document.createElement('canvas');t.width=t.height=320;drawPortrait(t,k);const d=t.getContext('2d').getImageData(0,0,320,320).data;let x0=320,y0=320,x1=0,y1=0;for(let y=0;y<320;y++)for(let x=0;x<320;x++)if(d[(y*320+x)*4+3]>20){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}if(x1>x0){const w=x1-x0+1,h=y1-y0+1,s=Math.min(84/w,84/h),g=c.getContext('2d');g.imageSmoothingEnabled=w>84||h>84;g.drawImage(t,x0,y0,w,h,(96-w*s)/2,92-h*s,w*s,h*s)}}catch(_){}}
  if(f)c.onclick=f;r.appendChild(c)}}
/* 왕실 철퇴기사: 초원 후반 정예 (금빛 문지기 그림). 내려찍기(원) · 사슬 철퇴 휘두르기(부채꼴) */
ED.rmace=Object.assign({id:'rmace',name:'왕실 철퇴기사',mi:0,h:30,mv:'heavy',hp:640,sp:25,dmg:19,xp:24,beh:'n22',dc:'rock',r:9},{elite:1,kbi:1,anim:'rmace',rkArt:1});
ANIM.rmace={idle:[[0,0,1,1,0,0,0,1,1]],walk:[[0,0,1,1,0,0,0,1,1]]};
for(let i=6;i<WAVES.length;i++)WAVES[i].push(['rmace',.12+(i-6)*.03]);
AI22.rmace=function(e,dt,d,dx,dy,ux,uy,sp){e.asl=1;if(e.cs==null){e.cs='go';e.ct=rand(.8,1.4)}e.ct-=dt;e.at=(e.at||0)+dt;const S=(s,t)=>{e.cs=s;e.ct=t;e.at=0;e.n=0;e.dfr=null;e.act=null};e.rmMv=0;
 if(e.cs==='go'){if(e.ct<=0&&d<eR(e)+48){if(Math.random()<.5){S('slam',1.9);e.f=dx<0?-1:1;const X=e.x+e.f*22,Y=e.y+e.h*.42-2;e.tx=X;e.ty=Y;WARN.push({k:'c',x:X,y:Y,r:34,t:0,life:1,col:'#ff3030',own:e})}else{S('swp',1.7);e.ba=Math.atan2(dy,dx);e.f=dx<0?-1:1;WARN.push({k:'cone',x:e.x,y:e.y+10,L:66,a:e.ba,sp:1.2,t:0,life:.9,col:'#ff3030',own:e})}return[0,0]}
  if(d<eR(e)+12)return[0,0];e.rmMv=1;return[ux*sp,uy*sp]}
 if(e.cs==='slam'){if(!e.n&&e.at>=1){e.n=1;sfx('boom');addShake(5,.25);xfx('himp',e.tx,e.ty+2,.6,1.1);if(Math.hypot(P.x-e.tx,(P.y+10-e.ty)*1.35)<34)hurtP(e.dmg*1.6,false,e)}if(e.ct<=0)S('go',rand(.8,1.3));return[0,0]}
 if(e.cs==='swp'){if(!e.n&&e.at>=.9){e.n=1;sfx('slash');addShake(3,.18);if(d<70&&Math.abs(angDiff(Math.atan2(dy,dx),e.ba))<1.2){hurtP(e.dmg*1.25,false,e);if(P.angel<=0)P.kx=Math.cos(e.ba)*200*P.res}}if(e.ct<=0)S('go',rand(.8,1.3));return[0,0]}
 S('go',.5);return[0,0]};
function csCorpse(c){const i=Math.min(5,Math.floor(c.t/((c.boss?1.2:.6)/6))),fo=c.boss?3.2:1.4,a=c.t>fo?Math.max(0,1-(c.t-fo)/.8):1;if(a>0)qb36(c.bs+'_dt'+i,c.x,c.y,{fl:c.f<0,a})}
function rkPortrait(cv,silh){if(!cv)return;const g=cv.getContext('2d');g.clearRect(0,0,cv.width,cv.height);const go=()=>{const q=QB36.rk_id0;if(!q||!BS36.naturalWidth){setTimeout(go,200);return}const s=Math.min((cv.width-6)/q[2],(cv.height-6)/q[3]);g.imageSmoothingEnabled=true;g.drawImage(BS36,q[0],q[1],q[2],q[3],(cv.width-q[2]*s)/2,cv.height-3-q[3]*s,q[2]*s,q[3]*s);if(silh){g.globalCompositeOperation='source-atop';g.fillStyle='#0c0a10';g.fillRect(0,0,cv.width,cv.height);g.globalCompositeOperation='source-over'}};go()}
{const o=spawnE;spawnE=function(t,x,y){if(t==='rmace'&&G&&!G.test&&(G.cast||E.some(e=>!e.dead&&e.type==='rmace')))t='orc';const e=o(t,x,y);if(e&&t==='rmace'){e.w=22;e.h=30}return e}}

/* 왕성 보스가 죽으면: 흰 번쩍임은 약하게, 보물은 쓰러지는 동작과 대사가 끝난 뒤 시체 옆에 */
{const o=kill;kill=function(e){if(!(e&&e.csArt&&!e._kl&&G&&G.cast))return o(e);const n0=PK.length,f0=G.flash||0,mc=mapCleared;let mcE=null;mapCleared=x=>{mcE=x};try{o(e)}finally{mapCleared=mc}if(mcE)G.csMC={t:G.t+4.2,e:mcE};if(e.csArt==='bk'&&!G.csKL){G.csKL=1;G.csKLine={t:G.t+1.1,o:{x:e.x,y:e.y,h:e.h,f:1}};rlEv('묶인 왕 '+Math.round(G.t-(G.csT4||G.csT3||G.t))+'초')}const L=PK.splice(n0),side=e.x<P.x?-34:34;for(const p of L)p.x+=side;G.flash=Math.min(G.flash||0,Math.max(f0,.12));(G.csLoot=G.csLoot||[]).push({t:G.t+(e.csArt==='bk'?3.9:2.3),L,x:e.x+side,y:e.y});if(e.csArt==='gk')toast('🚪 문지기를 쓰러뜨렸다',2200)}}
function csLootTick(){if(G&&G.csKLine&&G.t>=G.csKLine.t){const q=G.csKLine;G.csKLine=null;say(q.o,'…이제, 네가 앉을 차례다.','boss',3.6,1)}if(G&&G.csMC&&G.t>=G.csMC.t){const q=G.csMC;G.csMC=null;mapCleared(q.e)}if(!G||!G.csLoot||!G.csLoot.length)return;for(const q of G.csLoot)if(G.t>=q.t&&!q.done){q.done=1;for(const p of q.L)PK.push(p);part(q.x,q.y-6,'#ffd860',10,40,.5);sfx('coin')}G.csLoot=G.csLoot.filter(q=>!q.done)}
