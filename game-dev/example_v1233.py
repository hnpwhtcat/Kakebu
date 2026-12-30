import re
def run(s):
    R=s.rep;I=s.infn
    # ---------- 손맛 공통: 기절·빙결한 적도 밀린다 / 화면 밀림 / 튀어오르기
    R("if(e.frozen>0){e.frozen-=e.d.rsh?dt*2:dt;e.kx*=.8;e.ky*=.8;continue}if(e.stunT>0){e.stunT-=dt;e.kx*=.8;e.ky*=.8;continue}",
      "if(e.frozen>0){e.frozen-=e.d.rsh?dt*2:dt;kbSlide(e,dt,.5);continue}if(e.stunT>0){e.stunT-=dt;kbSlide(e,dt,1);continue}")
    R("function hsAdd(v){","""/* 기절·빙결 중에도 맞은 힘만큼 밀린다 */
function kbSlide(e,dt,k){const v=Math.hypot(e.kx||0,e.ky||0);if(v<4||e.dragged||e.thr||(e.d&&(e.d.boss||e.d.stat))){e.kx*=.8;e.ky*=.8;return}const ox=e.x+e.kx*k*dt,oy=e.y+e.ky*k*dt;e.x=ox;e.y=oy;if(!e.fly){obstPush(e,e.r||6);if(v>75&&!(e.slamCd>0)&&Math.hypot(ox-e.x,oy-e.y)>.3)wallSlam(e,v);if(e.roarK>G.t&&v>100&&!(e.rbN>=2)&&!e.dead)roarBump(e,v)}const q=Math.max(0,1-8*dt);e.kx*=q;e.ky*=q}
function kick(a,k,hs){G.kkx=Math.cos(a)*k;G.kky=Math.sin(a)*k*.8;if(hs)G.hs=Math.max(G.hs||0,hs)}
function fling(e,vx,vy){if(e.dead||e.d.boss||e.d.duel||e.d.hero||e.d.stat)return;const q=e.d.elite||e.elite?.45:1;e.kx=vx*q;e.ky=vy*q}
function popUp(e,h,d){if(e.dead||e.d.boss||e.d.duel||e.d.hero||e.d.stat)return;const q=e.d.elite||e.elite?.4:1;e.lsS=G.t;e.lsD=d;e.lsA=G.t+d;e.lsH=h*q;e.lsL=1}
function hsAdd(v){""")
    # ---------- 원혼의 아가리: 한 번 누르면 콱! 콱! (데스나이트는 저주를 삼키며 마지막 한 입)
    s.setfn('useMaw',"""function useMaw(cg,aim){const V=SKV.maw,l=P.subs.maw-1,a=aim!=null?aim:mawAim(Math.min(64,V.r[l]*P.area),40+V.r[l]*.35),dk=dkVis();P.s15cd=V.cd[l]*P.bcdm;if(Math.abs(Math.cos(a))>.15)P.f=Math.cos(a)<0?-1:1;MWS=[];P.mwC=null;
 P.mwK={t:0,n:0,a,l,dk,R:Math.min(64,V.r[l]*(1+.15*cg)*P.area),d:skBase()*V.m[l]*(1+.3*cg),s:Math.min(1.35,(1+.15*cg)*P.area*(.68+.04*l))};P.pose={n:'cast',d:dk?.72:.42,t:0};snd('skDash',.5)}""")
    s.setfn('mawNext',"""function mawNext(){const K=P.mwK;if(!K)return;let c=0,n=0;const L=[];for(const e of E){if(e.dead||!(e.cx>0)||!(e.cxT>G.t)||!onScreen(e.x,e.y,6))continue;c+=e.cx*(e.d.boss?5:1);L.push(e)}
 const k=Math.min(1,c/10),D=50+7*k,RR=(40+38*k)*Math.min(1.2,P.area),a=nearest(P.x,P.y,120)?mawAim(RR,D):K.a;
 L.sort((p,q)=>q.cx-p.cx);for(const e of L){for(let i=0;i<e.cx&&MWG.length<10;i++)MWG.push({x:e.x+rand(-5,5),y:e.y-e.h*.5,t:-n++*.01});e.cx=0;e.cxT=0;e.cxI=G.t+1}
 if(Math.abs(Math.cos(a))>.15)P.f=Math.cos(a)<0?-1:1;MWS.push({k:'b',t:MWB-.12,a,c,q:k,l:K.l,s0:.75,s:.9+.65*k,R:RR,d:skBase()*MWM(K.l,c)*fam2()*.7,x:P.x+Math.cos(a)*30,y:P.y-6+Math.sin(a)*26});G.mwN=(G.mwN||0)+c;sfx('terror');P.zPul=Math.max(P.zPul||0,.3);
 const X=P.x+Math.cos(a)*D,Y=P.y+Math.sin(a)*D*.85;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur)continue;const dx=X-e.x,dy=Y-e.y,d=Math.hypot(dx,dy);if(d<RR+34&&d>6){fling(e,dx*7,dy*7);if(!e.d.boss&&!e.d.duel)e.stunT=Math.max(e.stunT||0,.3)}}}""")
    s.setfn('mawUpd',"""function mawUpd(dt){const K=P.mwK;if(K){K.t+=dt;const bite=(q,cu,end)=>MWS.push({k:'a',v:1.75,t:0,a:K.a+q,R:K.R,d:K.d*.5,l:K.l,s:K.s,cu,end,x:P.x,y:P.y-6});
  if(P.dead)P.mwK=null;else if(K.n===0){K.n=1;bite(-.18,1,0)}else if(K.n===1&&K.t>=.16){K.n=2;bite(.18,0,!K.dk);snd('skDash',.35)}else if(K.n===2){if(!K.dk)P.mwK=null;else if(K.t>=.3){mawNext();P.mwK=null}}}
 for(const g of MWG)g.t+=dt*2.2;if(MWG.length)MWG=MWG.filter(g=>g.t<.42);
 for(const m of MWS){m.t+=dt*(m.v||(m.t<MWB?1:1.35));const c=Math.cos(m.a),s=Math.sin(m.a)*.85;if(m.k==='a'){const u=Math.min(1,m.t/.24),q=u*(2-u),d=14+(26+m.R*.35)*q;if(m.t<.24){m.x=P.x+c*d;m.y=P.y-5+s*d}if(!m.h&&m.t>=.24){m.h=1;mawHit(m)}}
  else if(m.t<MWB){m.x=P.x+c*(30+3*m.q);m.y=P.y-6+s*(30+3*m.q)}
  else{const v=m.t-MWB,u=Math.max(0,Math.min(1,(v-.07)/.21)),q=u*u*(3-2*u),d0=30+3*m.q-8*Math.min(1,v/.07),d=d0+(18+2*m.q)*q;if(!m.h){m.x=P.x+c*d;m.y=P.y-6+s*d;if(v>=.28){m.h=1;mawHit(m)}}}}
 if(MWS.length)MWS=MWS.filter(m=>m.t<(m.k==='a'?.62:MWB+.7))}""")
    s.setfn('mawHit',"""function mawHit(m){const A=m.k==='a',c=Math.cos(m.a),s=Math.sin(m.a),o=A?4:6+16*m.q,X=m.x+c*o,Y=m.y+s*o;let n=0;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur)continue;const dx=(e.x-X)/(m.R+e.r),dy=(e.y-Y)/(m.R*.82+e.r);if(dx*dx+dy*dy>1)continue;
  n++;(SRC='maw',hitE)(e,m.d,P.x,P.y,0);if(e.dead||e.d.duel)continue;if(m.cu)crsAdd(e,1);const el=e.d.elite||e.elite;
  if(A&&!m.end)fling(e,(X+c*6-e.x)*7-Math.sin(m.a)*(m.cu?70:-70),(Y-e.y)*7+c*(m.cu?50:-50));else fling(e,c*(A?230:360)+(e.x-X)*4,s*(A?190:290)+(e.y-Y)*4);
  if(!e.d.boss)e.stunT=Math.max(e.stunT||0,A?(el?.12:.28):(el?.35:.7))}
 sfx('k_bone');if(A){sfx('crit');addShake(1.6,.1);if(n)kick(m.a+(m.cu?-.5:.5),3,m.end?.06:.035)}else{sfx('boom');snd('skLand',.6);if(n)sfx('crit');addShake(4+3*m.q,.26);kick(m.a,7,.09)}}""")
    R("P.mwC=dkVis()?{a:G.t+.55","P.mwC=dkVis()?{a:G.t+.55",0)
    # ---------- 죽음의 포효: 튕겨내고 → 저절로 영혼을 뜯어 → 삼키며 쾅
    R("P.roC=dkVis()&&!P.angel&&rL.length?{L:rL,a:G.t+.35,w:G.t+1.8,dmg:B*V.m[l]*1.34*(1+.3*cg)}:null;addShake(4+cg*2,.25);","P.roC=dkVis()&&!P.angel&&rL.length?{L:rL,a:G.t+.28,dmg:B*V.m[l]*.94*(1+.3*cg)}:null;addShake(4+cg*2,.25);if(rL.length)kick(P.f<0?Math.PI:0,2,.06);")
    R("if(P.hp<P.maxhp*.3){e.fearT=Math.max(e.fearT||0,.6+2+.25*l);e.rfr=1}","if(P.hp<P.maxhp*.2){e.fearT=Math.max(e.fearT||0,.6+2+.25*l);e.rfr=1}")
    f=s.fn('roNext');a=f.index("if(!L.length)return;");b=f.index("P.pose=null;P.castT=0;P.dkH3=null")
    f=f[:a]+"P.roC=null;if(!L.length)return;"+f[b:];f=f.replace("d:i*.018","d:0").replace("sfx('k_bone');snd('skDk',.35);addShake(1.5,.1)}","snd('skDk',.35)}").replace("P.swing=Math.max(P.swing||0,.8)","P.swing=Math.max(P.swing||0,.6)").replace("el?.5:.95","el?.35:.6")
    s.setfn('roNext',f)
    s.setfn('updRo',"""function updRo(dt){crsUpd(dt);if(P.roC&&!(P.dkT>0))P.roC=null;if(P.roC&&G.t>=P.roC.a&&!P.jmp&&!P.lng&&!P.roT)roNext();const T=P.roT;if(!T)return;T.t+=dt;
 if(!T.f){for(const o of T.L)if(!o.e.dead){o.x=o.e.x;o.y=o.e.y+o.e.h*.15}
  if(T.t>=ROT){T.f=1;let n=0;for(const o of T.L){const e=o.e;o.f=1;o.sx=o.x;o.sy=o.y-(e.h||20)*.7;if(e.dead)continue;n++;(SRC='roar',hitE)(e,T.dmg*.4*bfac(e),P.x,P.y,0);if(e.dead||e.d.boss)continue;const dx=P.x-e.x,dy=P.y-e.y,d=Math.hypot(dx,dy)||1,v=Math.max(60,Math.min(460,(d-24)*8));e.roarK=0;fling(e,dx/d*v,dy/d*v);if(!e.d.duel)e.stunT=Math.max(e.stunT||0,e.d.elite||e.elite?.35:.6)}
   if(n){sfx('k_bone');sfx('crit');addShake(2,.12);kick(P.f<0?0:Math.PI,3,.05)}}}
 else if(!T.b){let al=1;for(const o of T.L)if(!o.g){if((T.t-ROT)/roDur(o)>=1){o.g=1;if(P.dkT>0){const v=Math.min(.25,2-T.g,10-(P.roAdd||0));if(v>0){T.g+=v;P.roAdd=(P.roAdd||0)+v;P.dkT+=v}}}else al=0}
  if(al){T.b=T.t;const n=T.L.length,q=Math.min(1,n/10),RR=46+26*q;for(const o of T.L){const e=o.e;if(e.dead)continue;(SRC='roar',hitE)(e,T.dmg*.6*bfac(e),P.x,P.y,0);if(e.dead||e.d.boss)continue;const dx=e.x-P.x,dy=e.y-P.y,d=Math.hypot(dx,dy)||1;fling(e,dx/d*(330+130*q),dy/d*(270+110*q));if(!e.d.duel)e.stunT=Math.max(e.stunT||0,e.d.elite||e.elite?.3:.55)}
   if(KLF.fxSW)FX.push({k:'rsw',x:P.x,y:P.y+5,R:RR,t:0,life:.42,under:1});stBig(P.x,P.y,RR*.8);P.zIn=Math.max(P.zIn||0,.14);kick(P.f<0?Math.PI:0,5+3*q,.09);addShake(4+3*q,.26);sfx('boom');snd('skLand',.6);if(T.g>=.2)TX.push({x:P.x,y:P.y-38,v:'변신 +'+T.g.toFixed(1)+'초',t:0,col:'#ff5a6a',crit:true})}}
 if((T.b&&T.t>T.b+.34)||T.t>2.4||P.dead)P.roT=null}""")
    R("const ROQ=[2,3,3,3,4,4,6,6,7,7];","const ROT=.17,ROQ=[2,3,3,3,4,4,6,6,7,7];");R("Math.floor(P.roT.t/.09)","Math.floor(P.roT.t/.085)")
    s.setfn('roDur',"function roDur(o){return .2+Math.min(.12,Math.hypot(o.sx-P.x,o.sy-P.y)/900)}")
    f=s.fn('drawRo');f=f.replace("Math.floor(u/.06)","Math.floor(u/(ROT/5))").replace("if(u<.55)","if(u<ROT+.22)").replace("(1-(u-.3)/.25)","Math.max(0,1-(u-ROT)/.22)").replace("(u-.3)/roDur(o)","(u-ROT)/roDur(o)")
    f=f.replace("const s0=.42,","const s0=ROT+.06,").replace("if(i>=0)dpSpr('slS'+i,P.x+P.f*3,P.y-11,.8)","if(i>=0)dpSpr('slS'+i,P.x+P.f*3,P.y-11,i>=3?1.35:.8)")
    assert '.42' not in f and 'ROT+.06' in f;s.setfn('drawRo',f)
    # ---------- 산사태: 솟구친 뒤 연쇄 폭발까지 저절로
    R("dmg:dmg*.5,a:G.t+H*.6,w:G.t+H+1.15}:null;","dmg:dmg*.35,a:G.t+H+.05,w:G.t+H+1.15}:null;")
    R("if(P.lsC&&(G.t>P.lsC.w||!(P.dkT>0)))P.lsC=null;","if(P.lsC&&(G.t>P.lsC.w||!(P.dkT>0)))P.lsC=null;if(P.lsC&&G.t>=P.lsC.a)lsNext();")
    f=s.fn('lsNext');a=f.index("nxPress('landslide'");b=f.index("const n=[2,3,4]");f=f[:a]+f[b:];f=f.replace("t=.14+i*st","t=.06+i*st").replace("t:-t-.03","t:-t-.01").replace("P.lsHit=.14+n*st;lsCam(C.c,C.sn,C.L,.14+n*st);","P.lsHit=.06+n*st;");s.setfn('lsNext',f)
    R("(e,q.dmg*(e.d.boss?.7:bfac(e)),q.wv?e.x-q.ux*20:q.x,q.wv?e.y-q.uy*20:q.y,60);rockTrap(e);","(e,q.dmg*(e.d.boss?.7:bfac(e)),q.wv?e.x-q.ux*20:q.x,q.wv?e.y-q.uy*20:q.y,60);rockTrap(e);if(q.bl){popUp(e,15,.34);fling(e,(e.x-q.x)*5+q.ux*120,(e.y-q.y)*5+q.uy*90);if(!q.hk){q.hk=1;kick(-1.57,3,.04)}}")
    # ---------- 죽음의 안개: 깔아두는 기술로 (데스나이트는 더 오래)
    s.setfn('fogLive',"function fogLive(){return null}")
    R("if(id==='dfog'&&P.dkT>0&&fogLive()){if(!P.jmp){fogNext();updSkillBtns()}return}","");R("if(id==='maw'&&P.mwC&&P.dkT>0){if(!P.jmp&&G.t>=P.mwC.a){mawNext();updSkillBtns()}return}","")
    R("if(id==='roar'&&P.roC&&P.dkT>0){if(!P.jmp&&G.t>=P.roC.a){roNext();updSkillBtns()}return}","");R("if(id==='landslide'&&P.lsC&&P.dkT>0){if(!P.jmp&&G.t>=P.lsC.a){lsNext();updSkillBtns()}return}","")
    R("FGZ.push({x,y:y+10,R:Math.min(R,109),t:0,end:5,","FGZ.push({x,y:y+10,R:Math.min(R,109),t:0,end:P.dkT>0?6.5:5,")
    R("(id==='dfog'?!!fogLive():id==='maw'?!!(P.mwC&&G.t>=P.mwC.a):id==='roar'?!!P.roC:id==='flame'","(id==='dfog'||id==='maw'||id==='roar'?false:id==='flame'")
    R("const ag=!!P.lsC&&P.dkT>0;","const ag=false;");I('nxPend',"if(!(P.dkT>0)","if(id!=='lunge'&&id!=='flame'&&id!=='dpull')return false;if(!(P.dkT>0)")
    # ---------- 창 · 플레임 1타 · 질주 · 뼈 벽
    R("addShake(1.6,.08);sfx('k_bone');if(!e.d.boss&&!e.dead){b.drag=b.drag||[];","addShake(1.6,.08);sfx('k_bone');if(!b.hk){b.hk=1;kick(a,6,.07);sfx('crit')}if(!e.d.boss&&!e.dead){b.drag=b.drag||[];")
    I('useFlame',"G.dmgSrc='flame';for(const e of E){","G.dmgSrc='flame';let hn=0;for(const e of E){");I('useFlame',"flHit(e.x,e.y-e.h*.45,.7)}}G.dmgSrc=null;","flHit(e.x,e.y-e.h*.45,.7);hn++;fling(e,c*210+dx/(d||1)*90,sn*170+dy/(d||1)*70)}}G.dmgSrc=null;if(hn)kick(a,5,.055);")
    I('glideUpd',"(SRC='frost',hitE)(e,g.dmg*.5*bfac(e),P.x,P.y,60);addShake(2.5,.15);sfx('k_spark')","(SRC='frost',hitE)(e,g.dmg*.5*bfac(e),P.x,P.y,60);let hn=0;for(const e of g.hit){if(e.dead||e.d.boss)continue;hn++;popUp(e,8,.26);fling(e,Math.cos(g.a)*150+rand(-60,60),Math.sin(g.a)*120+rand(-60,60))}addShake(hn?3:2,.15);sfx('k_spark');if(g.hit.size){kick(g.a,5,.075);sfx('k_bone');sfx('crit')}")
    R("(SRC='bwall',hitE)(e,w.dmg*bfac(e),e.x-w.nx*4,e.y-w.ny*4,15)}","{(SRC='bwall',hitE)(e,w.dmg*bfac(e),e.x-w.nx*4,e.y-w.ny*4,15);if(w.t<.45&&!(e.bwP>G.t)){e.bwP=G.t+1;popUp(e,13,.32);if(!e.dead&&!e.d.boss&&!e.d.duel)e.stunT=Math.max(e.stunT||0,e.d.elite||e.elite?.15:.32);if(!(G.bwK>G.t)){G.bwK=G.t+.5;kick(-1.57,4,.055);sfx('crit')}}}}")
    # 기본 공격 공포 삭제
    R("if(P.dkT>0&&hits&&Math.random()<.04&&G.t>(P.dkFrCd||0)){P.dkFrCd=G.t+6;dkFear(0)}","")
    # ---------- 저주 폭발
    I('crsAdd',"e.cxI=G.t+1.5","e.cxI=G.t+3.5")
    I('crsUpd',"R=38*(x4?1.5:1)","R=38*(x4?1.25:1)");I('crsUpd',"b*.6*bfac(o)","b*.4*bfac(o)");I('crsUpd',":.3))",":.2))");I('crsUpd',"crsAdd(o,x4?2:1,2)","crsAdd(o,1,2)")
    # ---------- 낙뢰
    R("n:[2,3,4,4,5],m:[1.2,1.5,1.85,2.15,2.4],st:[.5,.6,.7,.7,.7]","n:[2,3,3,4,4],m:[1.2,1.5,1.85,2.15,2.4],st:[.4,.45,.5,.5,.5]")
    # ---------- 보스·맹장: 닿는 피해 없음, 진짜 공격은 더 아프게
    R("if(e.dmg>0&&!D.hvw&&d<eR(e)+5","if(e.dmg>0&&!D.hvw&&!D.boss&&!D.duel&&d<eR(e)+5")
    # ---------- 보스 근접 공격: 붉은 바닥 예고(0.6초 이상) → 예고한 곳만 맞는다, 더 아프고 더 자주
    R("function gbossHit(","""const BWA={bargul:{atk:[14,32,.6]},baal:{atk:[17,31,.62]},fhero:{atk:[18,30,.62]},lich:{atk:[16,34,.66]},gkeeper:{atk:[16,28,.62],atk3:[0,48,.96]},fking:{atk:[17,31,.66],atk3:[0,60,1]}},BDK={bargul:1.75,gkeeper:1.45,fhero:1.35,baal:1.5,fking:1.35,lich:1.5},BCD={bargul:1.9,gkeeper:1.5,fhero:1.35,baal:1.7,fking:1.4,lich:1.6};
function bossWu(e,dt,dx,dy){const A=BWA[e.type];if(!A||e.illu)return;
 if(!e.act&&!e.st){const k=dt*(BCD[e.type]-1);for(const c of ['cd','cd2','a1','a2'])if(e[c]!=null)e[c]-=k}
 if(e.type==='fhero'&&e.act==='atk4'&&e.at>=.3&&e.at<.62){if(!e.bwJ){e.bwJ=1;WARN.push(e.bwW={k:'c',x:e.jx,y:e.jy+10,r:44,t:0,life:.6,col:'#ff3030',own:e});e.bw=[e.jx,e.jy+10,44]}e.at-=dt*.47}else if(e.act!=='atk4')e.bwJ=0;
 const c=e.act&&A[e.act];if(c&&!e.hitDone){if(!e.bwOn){e.bwOn=1;const a=Math.atan2(dy,dx),W=Math.max(c[2],e.hitAt);e.bwf=dx<0?-1:1;e.bw=[e.x+Math.cos(a)*c[0],e.y+8+Math.sin(a)*c[0]*.6,c[1]];WARN.push(e.bwW={k:'c',x:e.bw[0],y:e.bw[1],r:c[1],t:0,life:W,col:'#ff3030',own:e});e.bwS=1-e.hitAt/W}e.at-=dt*e.bwS;e.f=e.bwf}
 else if(e.bwOn){e.bwOn=0;if(!e.act&&e.bwW)e.bwW.t=99}}
const bwIn=e=>e.bw&&Math.hypot(P.x-e.bw[0],(P.y+8-e.bw[1])/.6)<e.bw[2]*1.15+2;
function gbossHit(""")
    R("if(D.hvw)wuUpd(e,dt);","if(D.hvw)wuUpd(e,dt);else if(D.boss)bossWu(e,dt,dx,dy);")
    R("const a=Math.atan2(dy,dx);if(d<38)hurtP(e.dmg,false,e);","const a=Math.atan2(dy,dx);if(e.illu?d<30:bwIn(e))hurtP(e.dmg,false,e);")
    R("if(d<40&&Math.abs(angDiff(Math.atan2(dy,dx),e.ba))<1.4)hurtP(e.dmg,false,e);","if(bwIn(e))hurtP(e.dmg,false,e);")
    R("if(Math.hypot(P.x-hx,P.y-e.y)<34){hurtP(e.dmg,false,e);","if(bwIn(e)){hurtP(e.dmg,false,e);")
    R("if(Math.hypot(P.x-e.x,P.y-e.y)<52)hurtP(e.dmg*1.4,false,e)","if(bwIn(e))hurtP(e.dmg*1.4,false,e)")
    R("if(Math.hypot(P.x-e.x-e.f*14,P.y-e.y)<42)hurtP(e.dmg,false,e)","if(bwIn(e))hurtP(e.dmg,false,e)")
    R("if(Math.hypot(P.x-hx,P.y-e.y)<R){hurtP(e.dmg,false,e);","if(bwIn(e)){hurtP(e.dmg,false,e);")
    R("if(Math.hypot(P.x-e.x,P.y-e.y)<70)hurtP(e.dmg*1.3,false,e);","if(bwIn(e))hurtP(e.dmg*1.3,false,e);")
    R("if(Math.hypot(P.x-e.x,P.y-e.y)<56)hurtP(e.dmg*1.2,false,e);","if(bwIn(e))hurtP(e.dmg*1.2,false,e);")
    R("(d.boss?SV('bdmg')/100:1)*","(d.boss?SV('bdmg')/100*(BDK[type]||1.4):d.duel?1.25:1)*")
    # ---------- 일기토: 모르는 새 끝나지 않게
    R("if(!G.duR||G.t<G.duAt||P.dead","if(evBlocked()||evAct()||G.boss&&!G.boss.dead||E.some(e=>e.d.hero&&!e.dead))G.duAt=Math.max(G.duAt,G.t+15);if(!G.duR||G.t<G.duAt||P.dead")
    R("if(d<62&&!P.dead&&!(P.revT>0)&&!P.bare)duBegin();","C.nr=d<62&&!P.dead&&!(P.revT>0)&&!P.bare?(C.nr||0)+dt:0;if(C.nr>.8)duBegin();")
    R("if(e.st==='bow')dmg*=.2;","if(e.st==='bow')return false;{const u=e.max*.055,q=e.dw=Math.max(0,(e.dw||0)-u*(G.t-(e.dwT||0)));e.dwT=G.t;if(q>u*1.2)dmg*=.25;e.dw+=Math.min(dmg,u*1.5)}")
    # ---------- 진행 속도
    R("const PACE=.42,PACEX=.74;","const PACE=.273,PACEX=.5;")
    # ---------- 맵: 수는 비슷하게, 구성은 다르게
    R("const MCH={prairie:{n:1.3,h:.77,d:.85,g:.77,x:.77,s:1},grave:{n:.92,h:1.08,d:.88,g:1.05,x:1.4,s:.93},ice:{n:.55,h:1.6,d:1.2,g:1.85,x:2.6,s:1}};","const MCH={prairie:{n:.9,h:.9,d:.95,g:1.1,x:1.1,s:1.06},grave:{n:.8,h:1.08,d:.9,g:1.12,x:1.5,s:.93},ice:{n:.88,h:1.12,d:.98,g:1.16,x:1.63,s:1}};")
    R("*(G.map==='prairie'?.65:1);",";");R("0:G.mt<120?4:G.mt<300||G.map==='prairie'?5:6;","0:G.mt<120?4:G.mt<300?5:6;")
    R("const mapWaves=()=>","""/* 지역의 색: 초원은 달려드는 적, 묘지는 버티는 적, 성채는 대열과 기습 */
const MAPW={prairie:{rat:1.6,goblin:1.4,kobold:1.5,doberman:1.8,ldog:1.8,bat:1.3,ogre:.6,elder:.7},grave:{archer:1.35,gknight:1.4,coffin:1.4,bshield:1.8,worm:1.4,cspider:.7},ice:{fassn:1.8,orcar:1.35,cockat:1.2}};
setTimeout(()=>{for(const [m,W] of [['prairie',WAVES],['grave',GWAVES],['ice',IWAVES]])for(const L of W)for(const q of L)q[1]*=MAPW[m][q[0]]||1},0);
function iceLine(pt,i,n,bk){const a=Math.atan2(pt.y-P.y,pt.x-P.x),f=Math.max(1,Math.ceil(n*.64)),j=bk?i-f:i,m=bk?n-f:f,u=(j-(m-1)/2)*19,d=bk?28:0;return [pt.x+Math.cos(a)*d-Math.sin(a)*u,pt.y+(Math.sin(a)*d+Math.cos(a)*u)*.75]}
const mapWaves=()=>""")
    I('packSpawn',"const m=spawnE(tp,pt.x+Math.cos(a)*r,pt.y+Math.sin(a)*r*.7);","const IL=G.map==='ice'&&n>2?iceLine(pt,i,n,bk):null,m=spawnE(tp,IL?IL[0]:pt.x+Math.cos(a)*r,IL?IL[1]:pt.y+Math.sin(a)*r*.7);")
    I('mixT',"Math.random()<.22","Math.random()<(G.map==='grave'?.05:.22)")
    I('packWake',"o.wx=o.wy=null;","o.wx=o.wy=null;if(G.map==='prairie'&&!o.d.elite&&!o.elite)o.rsT=G.t+1.2;")
    R("d=Math.hypot(dx,dy)||1,ux=dx/d,uy=dy/d,sp=e.sp;\n  let vx=ux*sp,vy=uy*sp;e.f=dx<0?-1:1;if(D.hvw)","d=Math.hypot(dx,dy)||1,ux=dx/d,uy=dy/d,sp=e.sp*(e.rsT>G.t?1.6:1);\n  let vx=ux*sp,vy=uy*sp;e.f=dx<0?-1:1;if(D.hvw)")
    # ---------- 영구 스킬 정리
    DEL=['spull','execB','ctr','msteal','thrift','legion','rbd','chgs','mdur','sluck','ally','tenac']
    for k in DEL:
        m=re.search(r"\n\s*\{id:'"+k+r"',br:.*?\},?(?=\n)",s.t);assert m,k;s.t=s.t[:m.start()]+s.t[m.end():]
    R("mag=1+.12*k('spull');","mag=1.3;")
    R("\nif(SAVE.sk&&SAVE.sk.potu)","\n{let n=0;for(const k of "+str(DEL).replace(' ','')+")if(SAVE.sk&&SAVE.sk[k]){n+=+SAVE.sk[k]||1;delete SAVE.sk[k]}if(n){SAVE.sp=(SAVE.sp||0)+n;SAVE.treeRefund=(SAVE.treeRefund||0)+n;save()}}\nif(SAVE.sk&&SAVE.sk.potu)")
    # ---------- 설명 글
    R("안개를 5초 동안 깐다","안개를 5초 동안 깐다 (데스나이트 6.5초)")
    R("(3칸이면 터짐)<br>· 누르면 내 주변, 끌면 원하는 곳<br>· 데스나이트: <b>한 번 더 누르면 안개가 빨려 들어가며 안에 있는 적의 저주를 모두 터뜨림</b>'","(3칸이면 터짐)<br>· 누르면 내 주변, 끌면 원하는 곳'")
    R("· 물린 적에게 저주 1칸<br>· 누르면 가까운 적, 끌면 원하는 방향<br>· 데스나이트: 5초 안에 <b>한 번 더 누르면 화면에 보이는 저주를 모두 삼키고, 삼킨 만큼 커져서 문다</b> · ","· 두 번 연달아 물고, 물린 적에게 저주 1칸<br>· 누르면 가까운 적, 끌면 원하는 방향<br>· 데스나이트: <b>마지막에 화면의 저주를 모두 삼키고, 삼킨 만큼 커져서 한 번 더 문다</b> (저절로 이어짐) · ")
    R("· 내 체력이 30% 미만이면 튕겨난 적이 겁에 질려 도망침","· 내 체력이 20% 미만이면 튕겨난 적이 겁에 질려 도망침")
    R("<b>한 번 더 누르면 밀려난 적의 영혼을 뜯어내 삼킴 (피해 120~300%, 변신 시간 최대 +2초)</b>","<b>밀려난 적을 끌어당기며 영혼을 뜯어내고, 삼키는 순간 다시 터진다 (피해 120~300%, 변신 시간 최대 +2초)</b> · 저절로 이어짐")
    R("<b>한 번 더 누르면 같은 자리에서 연쇄 폭발 (피해 50%)</b>","<b>솟은 땅이 저절로 연쇄 폭발 (피해 35%)</b>")
    R("초 · 데스나이트 폭발 피해 ${pc(V.m[i])} + 저주 칸만큼`","초`") if s.t.count("초 · 데스나이트 폭발 피해 ${pc(V.m[i])} + 저주 칸만큼`")==1 else None
    R("· 데스나이트 2타 ${pc(MWM(i,0))}","· 데스나이트 마지막 물기 ${pc(MWM(i,0)*.7)}");R("~${pc(MWM(i,10))} (저주 10칸이면 최대)","~${pc(MWM(i,10)*.7)} (저주 10칸이면 최대)")
    R("return '내 체력 30% 미만일 때 적이","return '내 체력 20% 미만일 때 적이")
    R("'연속기 2타 피해 +50%'","'데스 풀 내던지기·포효 영혼 삼키기 피해 +50%'");R("'저주 폭발 범위 1.5배 · 전염 2배'","'저주 폭발 범위 1.25배'")
    # ---------- 기록
    R("' | 큰 한 방 '+(G.capN||0));","' | 큰 한 방 '+(G.capN||0));L.push('마지막 상태: 물약 '+(P.pot||0)+' | 변신 '+(P.dkT>0||P.dkDie?'중':'아님')+(G.boss&&!G.boss.dead?' | '+G.boss.d.name+' 남은 체력 '+Math.max(0,Math.round(G.boss.hp/G.boss.max*100))+'%':''));")
