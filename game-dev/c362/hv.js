/* 수확 (v12.36.2, HAN): 사신의 낫을 던지기 → 휘두르기로. 1타: 앞을 크게 쓸고 맞은 적 전부에 저주 1칸 · 낫은 곧 사라지고 칼 복귀 (평타 그대로)
   2타 (데스나이트만, 3초 안에 다시 누름): 강화된 낫이 나타나 반대로 되돌아 벰 · 저주 칸마다 더 아픔 · 저주는 남음. 수치는 SKV.scythe 한곳 */
const HV36=__HV36__,HVI=new Image();HVI.src='assets/hv36.webp?v=hv1';
const DKNS=__DKNS__;{const im=new Image();im.onload=()=>{ASSET.dkwns=im};im.src='assets/dkwns.webp?v=ns1';for(const p in DKNS)for(const n in DKNS[p])DKNS[p][n]=DKNS[p][n].concat(['dkwns',0])}
let HV=null;
/* 크기 (v12.36.3): 폰 세로 화면(보이는 폭 약 180)에서 옆으로 휘둘러도 낫 머리가 화면 안 · 낫 끝까지 약 80 (주인공 키의 약 1.8배) · 잔상 바깥 끝과 맞는 범위도 낫 머리 거리 */
const HVS={blade:.31,trail:.48,R:80};
const HVT={w1:.16,s1:.27,h1:.1,f1:.16,w2:.1,s2:.27,h2:.1,f2:.18},HVLG=[-22,-46,-62,-68,-58,-38,-14];
function hvSm(t){t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)}
function hvFace(aim){let a=aim;if(a==null){const t=lungeTarget(140);a=t?Math.atan2(t.y-P.y,t.x-P.x):(JOY&&JOY.active&&Math.hypot(JOY.dx,JOY.dy)>.25?Math.atan2(JOY.dy,JOY.dx):(P.f<0?Math.PI:0))}
 const L=Math.cos(a)<0,d=L?Math.atan2(Math.sin(a),-Math.cos(a)):a;return{L,d:Math.max(-1,Math.min(1,d))*180/Math.PI}}
/* 각도: 위가 0, 시계 방향 +, 오른쪽을 볼 때 기준. 왼쪽이면 좌우를 뒤집음 */
function hvStart(k,aim){const V=SKV.scythe,l=P.subs.scythe-1,f=k===1?hvFace(aim):{L:HV.L,d:HV.d},B=skBase();
 HV={k,t:0,L:f.L,d:f.d,l,hit:new Set(),dk:P.dkT>0,a:k===1?-40:215,wait:0,bd:B,B:0};P.hvHide=G.t+(k===1?HVT.w1+HVT.s1+HVT.h1+HVT.f1:HVT.w2+HVT.s2+HVT.h2+HVT.f2);
 if(Math.abs(f.d)<80)P.f=f.L?-1:1;if(k===1){P.s11cd=V.cd[l]*P.bcdm;snd('dash_slash',.4)}else{snd('scythe_catch',.6);addShake(1.4,.1)}}
function useHv(cg,aim){hvStart(1,aim)}
function hvNext(){if(!HV||!(HV.wait>G.t)||!(P.dkT>0))return;hvStart(2)}
function hvLocal(x,y){const c=HV,dx=(x-(P.x+(c.L?-3:3)))*(c.L?-1:1),dy=y-(P.y-12);let th=Math.atan2(dx,-dy)*180/Math.PI-c.d;return{d:Math.hypot(dx,dy),th}}
function hvUpd(dt){const c=HV;if(!c)return;if(P.dead||state!=='play'){HV=null;P.hvHide=0;return}
 if(c.k===0){if(G.t>c.wait)HV=null;return}
 c.t+=dt;const T=HVT,w=c.k===1?T.w1:T.w2,s=c.k===1?T.s1:T.s2,h=c.k===1?T.h1:T.h2,fo=c.k===1?T.f1:T.f2,a0=c.k===1?-40:215,a1=c.k===1?195:-35,pa=c.a;
 if(c.t<w){c.a=a0+(c.k===1?-6:6)*hvSm(c.t/w);c.B=0;c.u=-1}
 else if(c.t<w+s){const u=(c.t-w)/s;c.u=u;c.a=a0+(a1-a0)*hvSm(u);const i=Math.min(6,u*6),i0=Math.floor(i),fr=i-i0;c.B=(HVLG[i0]+(HVLG[Math.min(6,i0+1)]-HVLG[i0])*fr)*(c.k===2?1.08:1);hvHits(pa,c.a)}
 else if(c.t<w+s+h){if(c.u<=1)hvHits(c.a,a1);c.a=a1+(c.k===1?3:-3);c.B=0;c.u=2}
 else if(c.t<w+s+h+fo){c.u=3;c.B=0}
 else{if(c.k===1&&c.dk&&P.dkT>0){HV={k:0,wait:G.t+3,L:c.L,d:c.d};try{updSkillBtns()}catch(_){}}else HV=null;P.hvHide=0}}
function hvHits(a0,a1){const c=HV,V=SKV.scythe,R=HVS.R*Math.min(1.3,P.area||1),lo=Math.min(a0,a1),hi=Math.max(a0,a1),hx=P.x,hy=P.y-12;let n=0;
 for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||c.hit.has(e))continue;const q=hvLocal(e.x,e.y-(e.h||16)*.3);if(q.d>R+e.r||q.d<3)continue;
  let th=q.th;while(th<lo-180)th+=360;while(th>lo+180)th-=360;if(th<lo-10||th>hi+10)continue;c.hit.add(e);n++;
  if(c.k===1){(SRC='scythe',hitE)(e,c.bd*V.a[c.l]*bfac(e),hx,hy,40);if(!e.dead)crsAdd(e,1);if(n<=2)FX.push({k:'hvb',f:'b'+(n%2),x:e.x,y:e.y-(e.h||16)*.4,t:0,life:.25,r:(c.L?-1:1)*(th+c.d)})}
  else{const cx=(e.cxT>G.t?e.cx||0:0);(SRC='scythe',hitE)(e,c.bd*V.b[c.l]*(1+V.cx*cx)*bfac(e),hx,hy,60);if(n<=4)FX.push({k:'hvb',f:'x'+(cx>0?0:1),x:e.x,y:e.y-(e.h||16)*.4,t:0,life:.28,r:0})}}
 if(n){sfx('boom');if(c.k===2)addShake(2.2,.12)}}
function hvBlit(k,deg,s,al,fx,fy){const q=HV36[k];if(!q||!HVI.complete||!HVI.naturalWidth)return;lc.save();lc.globalAlpha*=al;lc.rotate(deg*Math.PI/180);if(fx||fy)lc.scale(fx?-1:1,fy?-1:1);lc.drawImage(HVI,q[0],q[1],q[2],q[3],-q[4]*s,-q[5]*s,q[2]*s,q[3]*s);lc.restore()}
function hvFrame(){const c=HV;lc.translate(LX(P.x+(c.L?-3:3)),LY(P.y-12));if(c.L)lc.scale(-1,1);lc.rotate(c.d*Math.PI/180)}
/* 잔상: 낫이 지나간 자리만 (앞 끝 6도, 뒤 끝 25도는 부드럽게) · 적보다 아래 */
function hvDrawU(){const c=HV;if(!c||c.k===0||c.u==null||c.u<0)return;const T=HVT,s0=c.k===1?T.w1+T.s1:T.w2+T.s2,
 tk=c.u<=1?0:Math.min(3,1+Math.floor((c.t-s0)/.07)),al=c.u<=1?Math.min(1,(c.u+.05)*3)*.8:Math.max(0,.8-(c.t-s0)*2.2);if(al<=0)return;
 const mir=c.k===2,lg=(c.B||0)/2,tr=mir?c.a+70-lg:c.a-70+lg,R=a=>(a-90)*Math.PI/180;
 let lo,hi,fl,fh;if(mir){lo=c.a-lg-3;hi=215;fl=6;fh=25}else{lo=-45;hi=c.a+lg+3;fl=25;fh=6}if(hi<=lo)return;
 const sl=[];const mid0=lo+fl,mid1=hi-fh;if(mid1>mid0)sl.push([mid0,mid1,1]);
 for(let k=0;k<5;k++){const a0=lo+fl*k/5,a1=lo+fl*(k+1)/5;if(a1<=hi)sl.push([a0,Math.min(a1,hi),(k+.5)/5])}
 for(let k=0;k<5;k++){const a1=hi-fh*k/5,a0=hi-fh*(k+1)/5;if(a0>=lo)sl.push([Math.max(a0,lo),a1,(k+.5)/5])}
 for(const [a0,a1,f] of sl){lc.save();hvFrame();lc.beginPath();lc.moveTo(0,0);lc.arc(0,0,HVS.R*1.25,R(a0),R(a1+.4),false);lc.closePath();lc.clip();hvBlit('t'+tk,tr-90,HVS.trail,al*f,false,mir);lc.restore()}}
/* 낫: 적보다 위 */
function hvDraw(){const c=HV;if(!c||c.k===0)return;const T=HVT,end=c.k===1?T.w1+T.s1+T.h1:T.w2+T.s2+T.h2,fo=c.k===1?T.f1:T.f2,al=c.t<end?1:Math.max(0,1-(c.t-end)/fo);if(al<=0)return;
 const BL=HV36._BL,b=Math.abs(c.B||0);let i=0;for(let j=1;j<BL.length;j++)if(Math.abs(Math.abs(BL[j])-b)<Math.abs(Math.abs(BL[i])-b))i=j;
 lc.save();hvFrame();hvBlit((c.k===2?'e':'n')+i,c.a,HVS.blade,al,c.k===2,false);lc.restore()}
function hvFxDraw(f){const q=HV36[f.f];if(!q)return;const k=f.t/f.life;lc.save();lc.translate(LX(f.x),LY(f.y));hvBlit(f.f,f.f[0]==='b'?f.r-90:0,f.f[0]==='b'?.22:.26,1-k*k,false,false);lc.restore()}
function hvFxAll(){for(const f of FX)if(f.k==='hvb')hvFxDraw(f)}
