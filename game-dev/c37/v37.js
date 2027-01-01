/* v12.37 (HAN 01-01 "낙뢰 떨어질때 멈춤 빼고는 다 넣고 만들자") */
/* 혹한의 질주 → 자동 스킬: 쿨타임이 돌아온 다음 대시가 지나간 길을 얼린다 (얼음 지역은 불씨 길). 예전 버튼의 절반쯤 */
function frDash(an){const l=(P.subs.frost||0)-1;if(l<0||G.t<(P.frRdy||0)||P.angel>0)return;const V=SKV.frost;P.frRdy=G.t+V.cd[l];
 P.frD={hit:new Set(),dmg:skBase()*V.m[l],fz:V.fz[l]*(P.arm==='frost'?1.5:1),lt:0,a:an,px:P.x,py:P.y};
 if(G.map==='ice')FX.push({k:'kl',g:'fxR',x:P.x,y:P.y+9,t:0,life:.32,s:.55,a:.95});else FX.push({k:'f9',n:'frB',x:P.x,y:P.y+11,s:.8,t:0,life:.45,a:.9});snd('ice_crack',.32)}
function frDashUpd(){const g=P.frD,ice=G.map==='ice',dx=P.x-g.px,dy=P.y-g.py,L=Math.hypot(dx,dy),st=Math.max(1,Math.ceil(L/8));
 for(let q=1;q<=st;q++){const px=g.px+dx*q/st,py=g.py+dy*q/st;
  for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||g.hit.has(e))continue;if(Math.hypot(e.x-px,e.y-py)<16+e.r){g.hit.add(e);(SRC='frost',hitE)(e,g.dmg*bfac(e),px,py,20);if(e.dead)continue;if(ice){e.brnT=G.t+2}else if(e.d.boss){e.cslT=G.t+1.5;e.cslS=Math.max(e.cslS||0,.4)}else{const t=g.fz*(e.d.elite||e.elite?.5:1);e.frozen=Math.max(e.frozen||0,t);e.frzS=G.t;e.frzE=G.t+t}}}
  g.lt+=L/st;if(g.lt>=(ice?9:14)){g.lt=0;if(ice)FBT.push({x:px,y:py+11,t:0,d:g.dmg*.12});else FTR.push({x:px,y:py+11,a:g.a,t:0})}}
 g.px=P.x;g.py=P.y}
function frDashEnd(){const g=P.frD;P.frD=null;if(!g)return;if(G.map==='ice')FX.push({k:'kl',g:'fxR',x:P.x,y:P.y+8,t:0,life:.4,s:.8,a:.8});else FX.push({k:'f9',n:'frB',x:P.x,y:P.y+11,s:.85,t:0,life:.4,a:.85});
 let hn=0;for(const e of g.hit){if(e.dead||e.d.boss)continue;hn++;popUp(e,6,.22);fling(e,Math.cos(g.a)*110+rand(-40,40),Math.sin(g.a)*90+rand(-40,40))}if(hn){addShake(2,.12);kick(g.a,3,.05);sfx('k_bone')}}
/* 수확 조준선: 실제로 맞는 부채꼴 (낫 끝까지) */
function hvAimDraw(aim,k){const f=k===2&&HV?(aim!=null?hvFace(aim):{L:HV.L,d:HV.d}):hvFace(aim),R=HVS.R*hvK(),a0=k===2?-35:-40,a1=k===2?215:195,
 cx=LX(P.x+(f.L?-3:3)),cy=LY(P.y-12),rd=a=>(a-90)*Math.PI/180;lc.save();lc.translate(cx,cy);if(f.L)lc.scale(-1,1);lc.rotate(f.d*Math.PI/180);
 const g=lc.createRadialGradient(0,0,4,0,0,R);g.addColorStop(0,'rgba(176,96,255,.03)');g.addColorStop(.75,'rgba(176,96,255,.14)');g.addColorStop(1,'rgba(176,96,255,.3)');lc.fillStyle=g;lc.beginPath();lc.moveTo(0,0);lc.arc(0,0,R,rd(a0),rd(a1),false);lc.closePath();lc.fill();
 lc.strokeStyle='#c890ff';lc.globalAlpha=.8;lc.lineWidth=1;lc.stroke();lc.restore()}
/* 타격감 (새 이펙트 없이 멈춤 · 흔들림 · 밀림 · 소리만) */
function hvDir(){const c=HV;return (c.L?Math.PI:0)+(c.L?-1:1)*c.d*Math.PI/180}
/* 낫이 지나가는 방향으로 쓸려 감 (1타 시계 방향, 2타 반대 · 왼쪽을 보면 뒤집힘) */
function hvPush(e,k,cx){if(e.dead)return;const c=HV,ph=Math.atan2(e.y-(P.y-12),e.x-P.x),sg=(k===1?1:-1)*(c.L?-1:1),d=ph+sg*Math.PI/2,m=k===2?1+.15*Math.min(4,cx||0):1;fling(e,(Math.cos(d)*120+Math.cos(ph)*45)*m,(Math.sin(d)*95+Math.sin(ph)*35)*m)}
/* 한 번 휘두를 때 한 번만: 처음 닿는 순간 살짝 멈춤 + 화면 밀림 · 2타는 저주가 많을수록 묵직하게 */
function hvFeel(cxs){const c=HV;if(c.fb)return;c.fb=1;sfx('boom');const a=hvDir();
 if(c.k===1){hsAdd(.05);kick(a,3)}else{const q=Math.min(1,(cxs||0)/8);addShake(2.2+2.6*q,.12+.08*q);hsAdd(.05+.05*q);kick(a,3+3*q);if(q>.5)sfx('k_bone')}}
/* 얼어붙은 창술사 새 그림 (art37/lancer37.py → ln37.webp, 아틀라스 24번) · 1.35배 */
const LN37=__LN37__;{const im=new Image();im.onload=()=>{ASSET.ln37=im};im.src='assets/ln37.webp?v=ln1'}
if(ANIM.lancer)Object.assign(ANIM.lancer,LN37);
/* 능력치는 레벨마다 저절로 오름 (HAN 01-01 "스탯카드는 자동으로 올라가게 하자", "응, 이 수치로") · 레벨 1 = 0, 30레벨에서 멈춤 · 스탯 카드는 없앰 */
const LVST={atk:.01,aspd:.015,critD:.015,area:.01,hp:.01,take:.005,spd:.005},LVCAP=30;/* 체력 +1%, 받는 피해 -0.5% (HAN 09:52, 봇에서 너무 쉬워서) */
for(const id of ['xatk','aspd2','haste','mspd','area','armor','hpp','atkp','pickup','mana'])if(SK[id])SK[id].off=1;
function lvQs(){return Math.min(LVCAP-1,Math.max(0,((P&&P.lv)||1)-1))}
function lvStatHTML(){const q=lvQs(),r=v=>+(v*q*100).toFixed(1);return `<div style="font-size:12px;line-height:1.6;margin:2px 0 4px">Lv ${P.lv}${P.lv>=LVCAP?' (능력치 최대)':''} · 레벨이 오르면 저절로 강해짐<br>공격력 +${r(LVST.atk)}% · 공격 속도 +${r(LVST.aspd)}% · 치명타 피해 +${r(LVST.critD)}%<br>스킬 범위 +${r(LVST.area)}% · 최대 체력 +${r(LVST.hp)}% · 받는 피해 -${r(LVST.take)}% · 이동 속도 +${r(LVST.spd)}%</div>`}
/* 헤이스트는 펫이 걸어 준다: 적이 몰리거나 정예·보스가 가까우면 6초 동안 공격 속도 +40%, 이동 속도 +25% · 25초에 한 번 · 토게피는 가끔 적에게 잘못 건다 */
function petHaste(){const p=PET;if(!p||G.test||P.dead||state!=='play'||(DU&&DU.on)||G.intro)return;if(p.k==='wolf'&&(p.down||p.gone))return;if(G.t<(P.phCd||0))return;
 let n=0,big=false;for(const e of E){if(e.dead||e.spawnT>0||e.type==='pika')continue;const d=Math.hypot(e.x-P.x,e.y-P.y);if(d<70)n++;if(d<120&&(e.d.boss||e.d.elite||e.elite))big=true}if(n<8&&!big)return;
 if(p.k==='tg'&&Math.random()<.15){let c=0;for(const e of E){if(c>=3)break;if(e.dead||e.spawnT>0||e.d.boss||e.d.elite||e.elite||Math.hypot(e.x-p.x,e.y-p.y)>80)continue;e.hsE=G.t+4;TX.push({x:e.x,y:e.y-e.h-6,v:'빨라졌다?!',t:0,col:'#ffb0e0'});c++}
  if(c){P.phCd=G.t+8;tgSay('앗… 잘못 걸었다~',1);sfx('k_spark');return}}
 P.phCd=G.t+25;P.hsS=G.t;P.hsT=G.t+6;P.hsA=1.4;P.hsM=1.25;TX.push({x:P.x,y:P.y-34,v:'헤이스트!',t:0,col:'#9fffd0'});sfx('k_spark');
 if(p.k==='tg')tgSay('헤이스트~♪');else if(p.k==='wolf')TX.push({x:p.x,y:p.y-22,v:'아우우!',t:0,col:'#c8d8ff'});else p.bub={v:'피카피카!',t:G.t,lv:0}}
const GNK=.5;/* 얼음맵 처음 2분의 서리 갉이 무는 힘 */
function hvK(){return Math.min(1.08,P.area||1)}
/* 토게피·펫 효과 그림 (art37/petfx37.py → pf37.webp) · 크기는 바꾸지 않음 · 표시는 가까운 적 8마리까지 */
const PF37=__PF37__,PFI=new Image();PFI.src='assets/pf37.webp?v=pf1';let PFQ=[];
function pfB(k,x,y,s,al){const q=PF37[k];if(!q||!PFI.complete||!PFI.naturalWidth)return;const w=q[2]/4*(s||1),h=q[3]/4*(s||1);lc.save();if(al!=null)lc.globalAlpha*=al;lc.drawImage(PFI,q[0],q[1],q[2],q[3],LX(x)-w/2,LY(y)-h/2,w,h);lc.restore()}
function pfOrb(x,y,rx,ry,n,ph,back,s){for(let i=0;i<n;i++){const a=ph+i*6.283/n;if((Math.sin(a)<0)===back)pfB('star',x+rx*Math.cos(a),y+ry*Math.sin(a),s)}}
function pfNear(L){return L.filter(e=>!e.dead).sort((a,b)=>Math.hypot(a.x-P.x,a.y-P.y)-Math.hypot(b.x-P.x,b.y-P.y)).slice(0,8)}
/* 결과: 주인공 머리 위 큰 글씨 (성공 분홍 · 꽝 회색 · 대박 금색) + 맞는 그림 */
function pfRes(kind,o,L){const id=o[0];TX.push({x:P.x,y:P.y-40,v:o[1]+(kind==='j'?'!!':''),t:0,col:kind==='j'?'#ffe23a':kind==='g'?'#ff9ad0':'#b8b8c8',crit:kind!=='b',big:kind==='j'?1.3:1.1});
 if(kind==='j')PFQ.push({k:'jk',t:0,life:1.1});
 if(kind==='g'&&(id==='heal'||id==='mana'||id==='shield'))PFQ.push({k:'bl',t:0,life:1.1});
 if((kind==='g'&&id==='stun')||(kind==='j'&&(id==='stop'||id==='boom')))PFQ.push({k:'st',t:0,life:kind==='j'&&id==='stop'?3:kind==='j'?1.5:1,L:pfNear(L.filter(e=>!e.d.boss))});
 if(kind==='g'&&id==='slow')PFQ.push({k:'sl',t:0,life:1.5,L:pfNear(L)})}
function pfUpd(dt){if(!PFQ.length)return;for(const f of PFQ)f.t+=dt;PFQ=PFQ.filter(f=>f.t<f.life)}
/* 아래 층: 헤이스트 바람은 주인공 뒤 · 감속 소용돌이는 발밑 · 흔드는 동안 별의 뒤쪽 절반 */
function pfDrawU(){if(P&&P.hsS!=null&&P.hsT>G.t&&!P.dead)pfB('hs'+[0,1,2,1][Math.floor(G.t*9)%4],P.x,P.y-9,1,Math.min(1,(P.hsT-G.t)/.5));
 for(const f of PFQ)if(f.k==='sl'){const i=Math.min(5,Math.floor(f.t/f.life*6));for(const e of f.L)if(!e.dead)pfB('sl'+i,e.x,e.y+(e.h||16)*.42-2)}
 const p=PET;if(p&&p.k==='tg'&&p.mt)pfOrb(p.x,p.y+1,13,5,5,p.mt.t*6,true)}
/* 위 층: 별의 앞쪽 절반 · 축복 · 기절 별 · 대박 */
function pfDrawO(){const p=PET;if(p&&p.k==='tg'&&p.mt)pfOrb(p.x,p.y+1,13,5,5,p.mt.t*6,false);
 for(const f of PFQ){const i=Math.min(5,Math.floor(f.t/Math.min(f.life,1.1)*6));
  if(f.k==='bl'&&f.t<1.1)pfB('bl'+i,P.x,P.y-18);
  else if(f.k==='jk'&&p&&f.t<1.1)pfB('jk'+i,p.x,p.y-10);
  else if(f.k==='st')for(const e of f.L)if(!e.dead&&e.stunT>0){const y=e.y-(e.h||16)*.62-4;pfOrb(e.x,y,9,3,4,G.t*7,true,.75);pfOrb(e.x,y,9,3,4,G.t*7,false,.75)}}}
