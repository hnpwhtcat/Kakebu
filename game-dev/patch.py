# v12.35 품질 패스. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
import json,os
H=os.path.dirname(os.path.abspath(__file__))
def run(s):
    R=s.rep;I=s.infn
    A35=json.load(open(H+'/art35.json'));STM=json.load(open(H+'/st35.json'))
    # ---------- 1. 새 그림판 불러오기 (anim23~25 = 20~22, q35 이펙트)
    R("'anim22','maw','dkwb'].map(n=>loadImg(","'anim22','maw','dkwb','anim23','anim24','anim25','q35'].map(n=>loadImg(")
    R("ASSET.dkwb=imgs[62];","ASSET.dkwb=imgs[62];ASSET.anim23=imgs[63];ASSET.anim24=imgs[64];ASSET.anim25=imgs[65];ASSET.q35=imgs[66];")
    R("fr[6]===19?ASSET.anim22:","fr[6]===22?ASSET.anim25:fr[6]===21?ASSET.anim24:fr[6]===20?ASSET.anim23:fr[6]===19?ASSET.anim22:",5)
    R("function animIm(k){return k===19?ASSET.anim22:","function animIm(k){return k===22?ASSET.anim25:k===21?ASSET.anim24:k===20?ASSET.anim23:k===19?ASSET.anim22:")
    R("case 'pr11':{const A=ANIM[b.an],L=A&&A.pr;if(!L||!ASSET.anim11)break;","case 'pr11':{const A=ANIM[b.an],L=A&&A.pr;if(!L||!animIm(L[0][6]))break;")
    R("lc.drawImage(ASSET.anim11,fr[0],fr[1],fr[7]","lc.drawImage(animIm(fr[6]),fr[0],fr[1],fr[7]")
    # ---------- 2. 몬스터 그림 교체 (행동은 그대로, 없는 줄은 비슷한 줄로)
    R("const ED={};","const A35="+json.dumps(A35['ANIM'],separators=(',',':'))+r""";
function a35(){if(!ANIM.fhero||ANIM.fhero.prN)return;const M={yeti:'yetiE',yetiN:'yeti'};const NEWK=['iknight','gguard','mFrost','mking','fsoldier','fassn','bloat','fhero','hDrum','mImp','mDig','mSquire','mPriest','mIce','mWraith','mXbow','mWisp','mArcher','sKnight','yeti','yetiN','fmage','iblade','ibrute','cguard','rshield','fassnS'];
 for(const k of NEWK){const N=A35[M[k]||k];if(!N)continue;const O=ANIM[k]||{},A=Object.assign({},N);
  for(const r in O){if(A[r])continue;if(r==='run')A.run=N.walk;else if(r==='pr'||r==='proj')A[r]=O[r];else if(r==='guard')A.guard=N.block||N.hit;else if(r==='vanish')A.vanish=N.death.slice(0,5);else if(r==='appear')A.appear=N.death.slice(0,5).reverse();else if(/^atk/.test(r))A[r]=N.atk;else if(r==='dodge')A.dodge=N.atk;else if(r==='rise')A.rise=N.death.slice().reverse();else A[r]=N[r]||N.idle}
  if(k==='fhero'&&O.pr){A.pr=[N.prN[1],N.prN[2]].concat(O.pr.slice(2));A.prN=N.prN}
  ANIM[k]=A}}
a35();
const ED={};""")
    R("for(const i in MFX)Object.assign(ANIM[i],MFX[i]);","for(const i in MFX)Object.assign(ANIM[i],MFX[i]);if(ANIM.fhero)delete ANIM.fhero.prN;a35();")
    # ---------- 3. 맵 구조물: 새 좌표표, 밀도(7번째 값)
    i=s.t.find('const STM=');j=s.t.find('};',i)+2;assert s.t[j:j+20].startswith('const STC'),s.t[j:j+40]
    s.t=s.t[:i]+'const STM='+json.dumps(STM,separators=(',',':'))+';'+s.t[j:]
    R("function stDim(k){const m=STM[k];return[m[2]/AHD,m[3]/AHD]}","function stDim(k){const m=STM[k],q=m[6]||1;return[m[2]/AHD/q,m[3]/AHD/q]}")
    R("if(p.k){const m=STM[p.k],w=m[2]/AHD,h=m[3]/AHD;","if(p.k){const m=STM[p.k],w=m[2]/AHD/(m[6]||1),h=m[3]/AHD/(m[6]||1);")
    R("const SK=1.5/AHD,m=STM[s.p+fi],w=m[2]*SK,h=m[3]*SK,pv=m[5]*SK;","const m=STM[fi===0&&s.p==='ang'?'hs'+(Math.abs(Math.round(s.x*7+s.y*13))%4):s.p+fi],SK=1.5/AHD/(m[6]||1),w=m[2]*SK,h=m[3]*SK,pv=m[5]*SK;")
    # ---------- 4. 새 이펙트 그림 (q35): 그리기 도우미와 짧은 이펙트 목록
    R("function drawWarn(w,k,cx,cy,S){",r"""const Q35="""+json.dumps(A35['Q35'],separators=(',',':'))+r""";let QF=[];
function q35d(n,X,Y,sx,sy,a,rot,ax){const q=Q35[n],im=ASSET.q35;if(!q||!im||a<=0)return;lc.save();lc.globalAlpha=Math.min(1,a);lc.translate(X,Y);if(rot)lc.rotate(rot);lc.drawImage(im,q[0],q[1],q[2],q[3],-(ax==null?q[4]:ax)*sx,-q[5]*sy,q[2]*sx,q[3]*sy);lc.restore()}
function qfx(g,x,y,w,life,o){QF.push(Object.assign({g,x,y,w,t:0,life,n:(Q35[g+'5']?6:Q35[g+'4']?5:4)},o||{}))}
function qfUpd(dt){if(!QF.length)return;for(const f of QF){f.t+=dt;if(f.fol){f.x=P.x;f.y=P.y+(f.oy||0)}}QF=QF.filter(f=>f.t<f.life)}
function qfDraw(cx,cy,top){for(const f of QF){if(!!f.top!==!!top)continue;const k=Math.min(.999,f.t/f.life),i=Math.floor(k*f.n),n=f.g+i,q=Q35[n];if(!q)continue;const s=f.w/Q35[f.g+'0'][2];if(f.add){lc.save();lc.globalCompositeOperation='lighter'}q35d(n,RP(f.x-cx),RP(f.y-cy),s,s,f.a||1,f.rot||0);if(f.add)lc.restore()}}
/* 붉은 예고: 원·부채꼴·직선 그림 (차오르는 5칸 + 터지는 1칸) */
function drawWarn(w,k,cx,cy,S){const X=RP(w.x-cx),Y=RP(w.y-cy),ap=Math.min(1,w.t/.1),fl=k>.93,fi=fl?5:Math.min(4,Math.floor(k*5));
 if(w.k==='c'){const b=Q35.tc0,s=w.r*S*2/b[2];q35d('tc'+fi,X,Y,s,s*1.15,ap);return}
 if(w.k==='l'){const b=Q35.tl0,q=Q35['tl'+fi],sx=w.L*S/b[2],sy=Math.max(.15,w.w*S*2/(b[3]*.8));q35d('tl'+fi,X,Y,sx,sy,ap,w.a,(q[2]-b[2])/2);return}
 const b=Q35.tk0,q=Q35['tk'+fi],s=w.L*S/b[2],sy=s*Math.max(.55,Math.min(1.5,w.sp/.75));q35d('tk'+fi,X,Y,s,sy,ap,w.a,(q[2]-b[2])/2)}
function drawWarnOld(w,k,cx,cy,S){""")
    R("for(const f of FX)if(f.under)drawFX(f,cx,cy);else if(f.split)drawFXHalf(f,cx,cy,0);","for(const f of FX)if(f.under)drawFX(f,cx,cy);else if(f.split)drawFXHalf(f,cx,cy,0);qfDraw(cx,cy,0);")
    R("for(const f of FX)if(!f.under){if(f.split)drawFXHalf(f,cx,cy,1);else drawFX(f,cx,cy)}","for(const f of FX)if(!f.under){if(f.split)drawFXHalf(f,cx,cy,1);else drawFX(f,cx,cy)}qfDraw(cx,cy,1);")
    R("function updXP(dt){if(!G||G.test)return;","function updXP(dt){qfUpd(dt);if(!G||G.test)return;fortUpd(dt);")
    # ---------- 5. 완벽 회피: 누구나 (영구 스킬은 데스나이트 시간·각성 보너스만), 반짝임 + 다음 공격 소용돌이
    R("if(P.dashInv>0&&SAVE.sk.pdodge&&!P.dead&&!G.over&&!(P.inv>0)&&!(P.revT>0)&&G.t>(P.pdCd||0))pDodge();","if(P.dashInv>0&&!P.dead&&!G.over&&!(P.inv>0)&&!(P.revT>0)&&G.t>(P.pdCd||0))pDodge();")
    R("function pDodge(){P.pdCd=G.t+2;G.smR=.4;G.flash=Math.max(G.flash||0,.18);P.critNext=true;TX.push({x:P.x,y:P.y-34,v:'완벽한 회피!',t:0,col:'#e0d0ff',crit:true});if(P.dkT>0)P.dkT+=1;else awkGain(8);sfx('k_spark')}",
      "function pDodge(){P.pdCd=G.t+2;G.smR=.4;G.flash=Math.max(G.flash||0,.12);P.critNext=true;P.pdE=G.t+3;G.pdN=(G.pdN||0)+1;TX.push({x:P.x,y:P.y-34,v:'완벽한 회피!',t:0,col:'#e0d0ff',crit:true});qfx('ds',P.x,P.y+4,46,.45,{fol:1,oy:4,add:1});qfx('dr',P.x,P.y+10,54,.5,{fol:1,oy:10});if(SAVE.sk.pdodge){if(P.dkT>0)P.dkT+=1;else awkGain(8)}sfx('k_spark')}")
    R("P.critNext=false;if(RB.length)runeSwing(","if(P.pdE>G.t&&hits&&fh){P.pdE=0;qfx('dw',fh.x,fh.y-fh.h*.45,34,.42,{top:1,add:1});hsAdd(.06)}P.critNext=false;if(RB.length)runeSwing(")
    # ---------- 6. 큰 타격·치명타: 짧은 멈춤 + 조금 밀림
    R("function hitE(e,dmg,sx,sy,kb,melee,crit){","function hitE(e,dmg,sx,sy,kb,melee,crit){const r35=hitE0(e,dmg,sx,sy,kb,melee,crit);if(r35&&e&&crit&&!e.d.hero){const big=e.d.elite||e.elite||e.d.boss||dmg>=e.max*.2;if(big||melee)hsAdd(big?.06:.045);if(e.kbi&&!e.d.boss&&!e.dead){const a=Math.atan2(e.y-sy,e.x-sx);e.kx+=Math.cos(a)*45;e.ky+=Math.sin(a)*45}}return r35}\nfunction hitE0(e,dmg,sx,sy,kb,melee,crit){")
    # ---------- 7. 얼음 몹
    R("['yeti','설인',0,42,'heavy',460,18,22,18,'yeti','dust',{elite:1,kbi:1,anim:'yeti'}],","['yeti','철갑 설인',0,46,'heavy',460,18,22,18,'yeti','dust',{elite:1,kbi:1,anim:'yeti'}],\n ['yetiN','설인',0,40,'heavy',110,22,18,6,'yeti','dust',{kbi:1,anim:'yetiN',grp:[1,2]}],\n ['fmage','서리 마법사',0,30,'walk',70,30,13,6,'fmage','dust',{anim:'fmage',grp:[1,2]}],\n ['iblade','얼음 칼날 짐승',0,34,'beast',130,40,16,8,'iblade','dust',{anim:'iblade',grp:[1,2]}],\n ['ibrute','철갑 거인',0,56,'heavy',900,16,26,24,'ibrute','rock',{elite:1,kbi:1,anim:'ibrute'}],")
    R("const HVNO={queen:1,","const HVNO={ibrute:1,iblade:1,fmage:1,queen:1,")
    R("""    else if(e.cd<=0&&d<eR(e)+18){e.act='atk';e.at=0;e.ad=1;e.hitAt=.6;e.hitDone=false;e.cd=2}
    else if(e.cd2<=0&&d>60&&d<210){e.act='atk2';e.at=0;e.ad=1.05;e.hitAt=.62;e.hitDone=false;e.cd2=rand(4,6)}""",
      """    else if(e.cd<=0&&d<eR(e)+64){e.act='atk';e.at=0;e.ad=1.1;e.hitAt=.7;e.hitDone=false;e.cd=e.type==='yetiN'?3:2.4;e.jx=P.x;e.jy=P.y;e.jx0=e.x;e.jy0=e.y;WARN.push({k:'c',x:e.jx,y:e.jy+8,r:30,t:0,life:.7,col:'#ff3030',own:e})}
    else if(e.cd2<=0&&d>80&&d<210){e.act='atk2';e.at=0;e.ad=1.05;e.hitAt=.62;e.hitDone=false;e.cd2=rand(4,6)}""")
    R("""    if(e.act){vx=vy=0;e.at+=dt;if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;
      if(e.act==='atk'){const hx=e.x+e.f*14;ring(hx,e.y+6,4,30,'#dff4ff',.4,3);addShake(3,.2);sfx('boom');for(let i=0;i<10;i++)zpart(hx+rand(-8,8),e.y+6,'#eaf6ff',rand(30,70),2,'');if(Math.hypot(P.x-hx,P.y-e.y)<32){hurtP(e.dmg,false,e);if(P.angel<=0){P.kx=e.f*160*P.res;P.ky=uy*50*P.res}}}""",
      """    if(e.act){vx=vy=0;e.at+=dt;if(e.act==='atk'&&e.jx!=null){const k=Math.max(0,Math.min(1,(e.at-.3)/(e.hitAt-.3)));if(e.at>.3&&e.at<=e.hitAt){e.x=e.jx0+(e.jx-e.jx0)*k;e.y=e.jy0+(e.jy-e.jy0)*k;e.lift=Math.sin(k*3.14)*20;e.f=e.jx<e.jx0?-1:1}else e.lift=0}
     if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;
      if(e.act==='atk'){const hx=e.x,hy=e.y;e.lift=0;qfx('hl',hx,hy+6,64,.55);addShake(3,.2);sfx('boom');if(Math.hypot(P.x-hx,(P.y-hy)*1.2)<33){hurtP(e.dmg,false,e);if(P.angel<=0){P.kx=e.f*160*P.res;P.ky=uy*50*P.res}}}""")
    R("   case 'iarch':{e.cd=(e.cd==null?rand(1,2.2):e.cd)-dt;",r"""   case 'fmage':{e.cd=(e.cd==null?rand(1,2.2):e.cd)-dt;
    if(e.act){vx=vy=0;e.at+=dt;if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;eShoot(e,'aproj',Math.atan2(P.y-e.y,P.x-e.x),140,e.dmg,3,2.6,{ap:'fmage',nf:4,slowP:1});sfx('k_spark')}if(e.at>=e.ad)e.act=null}
    else{if(d<95){vx=-ux*sp;vy=-uy*sp}else if(d<150){vx=-uy*sp*.4*(e.ph>3?1:-1);vy=ux*sp*.4*(e.ph>3?1:-1)}
     if(e.cd<=0&&d<185){e.act='atk';e.at=0;e.ad=1;e.hitAt=.7;e.hitDone=false;e.cd=rand(2.6,3.6)}}
    break}
   case 'iblade':{e.cd=(e.cd==null?rand(.5,1.2):e.cd)-dt;
    if(e.act==='atk'){vx=vy=0;e.at+=dt;if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;const pa=Math.atan2(P.y-e.y,P.x-e.x);if(d<eR(e)+46&&Math.abs(angDiff(pa,e.ba))<.8){hurtP(e.dmg*1.2,false,e);if(P.angel<=0){P.kx=Math.cos(e.ba)*130*P.res;P.ky=Math.sin(e.ba)*100*P.res}}sfx('slash');addShake(2,.12)}if(e.at>=e.ad)e.act=null}
    else if(e.cd<=0&&d<eR(e)+34){const a=Math.atan2(dy,dx);e.act='atk';e.at=0;e.ad=1.05;e.hitAt=.62;e.hitDone=false;e.cd=rand(1.8,2.6);e.ba=a;e.f=dx<0?-1:1;WARN.push({k:'cone',x:e.x,y:e.y+4,a,L:eR(e)+50,sp:.8,t:0,life:.62,col:'#ff3030',own:e})}
    break}
   case 'ibrute':{e.cd=(e.cd==null?1.5:e.cd)-dt;
    if(e.act==='atk'){vx=vy=0;e.at+=dt;if(!e.hitDone&&e.at>=e.hitAt){e.hitDone=true;const R=58;qfx('hl',e.x,e.y+6,R*2.3,.6);addShake(6,.35);hsAdd(.06);sfx('boom');if(Math.hypot(P.x-e.x,(P.y-e.y)*1.2)<R){hurtP(e.dmg*1.5,false,e);if(P.angel<=0){P.kx=ux*210*P.res;P.ky=uy*160*P.res}}}if(e.at>=e.ad)e.act=null}
    else if(e.cd<=0&&d<72){e.act='atk';e.at=0;e.ad=1.45;e.hitAt=.9;e.hitDone=false;e.cd=rand(3,4);WARN.push({k:'c',x:e.x,y:e.y+8,r:58,t:0,life:.9,col:'#ff3030',own:e,big:1})}
    break}
   case 'iarch':{e.cd=(e.cd==null?rand(1,2.2):e.cd)-dt;""")
    R("if(b.slowP)P.slowT=1.5*P.res;","if(b.slowP)P.slowT=1.5*P.res;if(b.ap==='fmage')qfx('sl',P.x,P.y+10,40,.7,{fol:1,oy:10});")
    R("    else if(e.act==='atk2'){e.at+=dt;vx=-ux*sp*2.2;vy=-uy*sp*2.2;if(e.at>=e.ad)e.act=null}","    else if(e.act==='atk2'){if(!e.shk&&e.type==='fassn'&&d<150){e.shk=1;eShoot(e,'aproj',Math.atan2(dy,dx),170,e.dmg*.6,3,1.4,{ap:'fassnS',nf:4});sfx('slash')}e.at+=dt;vx=-ux*sp*2.2;vy=-uy*sp*2.2;if(e.at>=e.ad){e.act=null;e.shk=0}}")
    R("for(let i=0;i<IWAVES.length;i++){if(i>=2)IWAVES[i].push(['cguard',.55+i*.05]);","for(let i=0;i<IWAVES.length;i++){if(i>=2)IWAVES[i].push(['fmage',.45+i*.04]);if(i>=3)IWAVES[i].push(['iblade',.35+i*.03],['yetiN',.3+i*.03]);if(i>=2)IWAVES[i].push(['cguard',.55+i*.05]);")
    R("const MIXS={","const MIXS={cguard:['fmage','orcar'],iblade:['fmage'],")
    # ---------- 8. 크기: 근위병·방패병 판정, 산사태
    R("for(const k in ED){const d=ED[k];d.hvw=","ED.cguard.r=16;ED.rshield.r=17;ED.yetiN.r=12;ED.iblade.r=12;ED.ibrute.r=17;\nfor(const k in ED){const d=ED[k];d.hvw=")
    R("landslide:{n:4,max:1.5,k:.5,cd:'s4cd'}","landslide:{n:4,max:.8,k:.5,cd:'s4cd'}")
    # ---------- 9. 이어하기: 시간·처치 수·진행 중 표시가 0으로 돌아가던 것
    R("cur={mt:G.mt,f:Object.fromEntries(MK.map(k=>[k,!!G[k]])),adv:!!G.advDone,advAt:G.advAt};\n localStorage.setItem(RKEY","cur={mt:G.mt,rt:G.mrt||0,mk:G.mk||0,f:Object.fromEntries(MK.map(k=>[k,!!G[k]])),adv:!!G.advDone,advAt:G.advAt};\n localStorage.setItem(RKEY")
    R("G.ms[R.map]=R.cur;G.map='_';enterMap(R.map);delete G.ms._;","G.ms[R.map]=Object.assign({},R.cur,{rt:R.cur&&R.cur.rt!=null?R.cur.rt:(R.G.mrt||0),mk:R.cur&&R.cur.mk!=null?R.cur.mk:(R.G.mk||0)});G.map='_';enterMap(R.map);delete G.ms._;for(const k of ['riftDone','riftAt','riftAt2','roboDone','pikaSeen','gate300','gate600','thT','cnT','pq'])if(R.G[k]!==undefined)G[k]=Array.isArray(R.G[k])?R.G[k].slice():R.G[k];")
    # ---------- 10. 성채
    fort(s)

def fort(s):
    R=s.rep;I=s.infn
    R("add('shrine',3,1.5,4,i=>({c:'RBY'[i]}));add('camp',4,2,5,i=>({ld:i%2?0:1}));saveXP()}","add('fort',1,2.3,3.4);add('camp',3,2,5,i=>({ld:i%2?0:1}));saveXP();fortSync()}")
    R("for(const o of XPT)if(o.t==='camp'&&o.st===1){o.st=0;o.sp=0}}","for(const o of XPT){if(o.t==='camp'&&o.st===1){o.st=0;o.sp=0}if(o.t==='fort'&&(o.st===1||o.st===2))o.st=0}fortSync()}")
    R("function xpNear(){return XPT.filter(o=>(o.t!=='shrine'||!o.st)","function xpNear(){return XPT.filter(o=>(o.t!=='shrine'||!o.st)&&(o.t!=='fort'||o.st<6)")
    R("function xpColor(o){return o.t==='camp'?","function xpColor(o){return o.t==='fort'?'255,170,60':o.t==='camp'?")
    R("{camp:'몬스터 야영지',altar:'보스 제단',shrine:'고대 성소'}[o.t]","{camp:'몬스터 야영지',altar:'보스 제단',shrine:'고대 성소',fort:'폐허 성채'}[o.t]")
    R("function drawTower(o){const d=Math.hypot(P.x-o.x,P.y-o.y),u=o.st?G.t-(o.ut==null?-99:o.ut):0,k=!o.st?(d<(o.kc===1?84:72)?1:0):u<.9?2:3;","function drawTower(o){const d=Math.hypot(P.x-o.x,P.y-o.y),u=o.st?G.t-(o.ut==null?-99:o.ut):0,k=o.lock?0:!o.st?(d<(o.kc===1?84:72)?1:0):u<.9?2:3;")
    R("if(Math.hypot(ox,oy)<SCH*.75){c.bb=[0,0,0,0];return c}","if(Math.hypot(ox,oy)<SCH*.75||(FORT&&FORT.map===G.map&&Math.abs(ox-FORT.x)<SCH/2+FORT.hw+70&&Math.abs(oy-FORT.y)<SCH/2+FORT.hh+70)){c.bb=[0,0,0,0];return c}")
    R("function stBlock(x,y){if(!G)return false;","function stBlock(x,y){if(!G)return false;if(fortIn(x,y,60))return true;")
    R("function stList(list){if(!ASSET.struct)return;","function stList(list){if(!ASSET.struct)return;if(FORT&&FORT.map===G.map&&Math.abs(FORT.x-P.x)<VW+FORT.hw&&Math.abs(FORT.y-P.y)<VH+FORT.hh){for(const p of FORT.pcs)if(Math.abs(p.x-P.x)<VW*.8+40&&Math.abs(p.y-P.y)<VH*.8+60)list.push({isS:p,y:p.y-4});list.push({isTw:FORT.sh,y:FORT.sh.y})}")
    I('stNear',"}}return o}","}}if(FORT&&FORT.map===G.map&&Math.abs(FORT.x-x)<FORT.hw+R+40&&Math.abs(FORT.y-y)<FORT.hh+R+40)for(const q of FORT.cir)if(Math.abs(q.x-x)<R+8&&Math.abs(q.y-y)<R+8)o.push(q);return o}")
    R("if(!D.boss&&!D.stat&&!D.hero&&!e.camp&&e.type!=='lcow'","if(!D.boss&&!D.stat&&!D.hero&&!e.camp&&!e.fort&&e.type!=='lcow'")
    R("function genXP(){",r"""/* ==== v12.35 폐허 성채: 한 판에 하나, 벽과 문 하나, 정예 수비대 2파(3마리씩), 깨면 안쪽 성소에서 축복 1개 ==== */
var FORT=null;
const FBL={atk:['공격력 +15%','⚔️'],spd:['이동 속도 +12%','💨'],crit:['치명타 +8%','🎯']};
const FGR={prairie:{f:['orc','goblin'],b:['gShaman'],cap:'orcChamp'},grave:{f:['bshield','gknight'],b:['archer'],cap:'gguard'},ice:{f:['cguard'],b:['fmage','orcar'],cap:'ibrute'}};
function fortIn(x,y,m){const F=FORT;return !!(F&&F.map===G.map&&Math.abs(x-F.x)<F.hw+(m||0)&&Math.abs(y-F.y)<F.hh+(m||0))}
function fortSync(){const o=XPT.find(o=>o.t==='fort');FORT=o?fortBuild(o):null;STC.clear()}
function fortBuild(o){const ic=G.map==='ice',K=ic?{h:'iw1',v:'iv1',tl:'ictl',tr:'ictr',bl:'icbl',br:'icbr',po:'it1'}:{h:'pw1',v:'pv1',tl:'pctl',tr:'pctr',bl:'pcbl',br:'pcbr',po:'pil0'};
 const F={o,x:o.x,y:o.y,hw:118,hh:78,map:G.map,pcs:[],cir:[]},add=(k,x,y)=>{if(STM[k])F.pcs.push({k,x:Math.round(x),y:Math.round(y)})};
 const [hw]=stDim(K.h),[cw,ch]=stDim(K.tl),[bw,bh]=stDim(K.bl),[vw,vh]=stDim(K.v),x0=F.x-F.hw,x1=F.x+F.hw,yT=F.y-F.hh,yB=F.y+F.hh,gx=F.x,G2=30;
 add(K.tl,x0+cw/2,yT+(ch-28));add(K.tr,x1-cw/2,yT+(ch-28));let x=x0+cw-1;while(x+hw<=x1-cw+hw*.5){add(K.h,x+hw/2,yT);x+=hw-1}
 add(K.bl,x0+bw/2,yB);add(K.br,x1-bw/2,yB);x=x0+bw-1;while(x+hw<=x1-bw+hw*.5){if(Math.abs(x+hw/2-gx)>G2)add(K.h,x+hw/2,yB);x+=hw-1}
 const pw=stDim(K.po)[0];add(K.po,gx-G2-pw*.2,yB+3);add(K.po,gx+G2+pw*.2,yB+3);
 for(const s of [-1,1]){const vx=s<0?x0+vw/2:x1-vw/2;for(let y=yT+ch-28+vh*.45;y<yB-bh+28+vh*.6;y+=vh*.45)add(K.v,vx,y)}
 for(const p of F.pcs){const m=STM[p.k];if(m[4]&&m[4].length)for(const q of m[4])F.cir.push({x:p.x+q[0],y:p.y+q[1],by:p.y+q[1],r:4.5,st:1});else F.cir.push({x:p.x,y:p.y-3,by:p.y-3,r:8,st:1})}
 F.pcs.sort((a,b)=>a.y-b.y);F.sh={x:F.x,y:F.y-18,c:'Y',st:o.st>=6?1:0,ut:-99,lock:o.st<5};F.gate={x:gx,y:yB+18};return F}
function fortSpawn(w){const F=FORT,C=FGR[G.map]||FGR.prairie,L=w===1?[C.f[0],C.f[C.f.length-1],C.b[0]]:[C.cap,C.f[0],C.b[C.b.length-1]];
 L.forEach((t,i)=>{if(!ED[t])return;const back=C.b.includes(t),x=F.x+(i-1)*42,y=F.y-(back?44:2)-(w===2&&!i?8:0),e=spawnE(t,x,y);e.fort=w;e.og='f';e.spawnT=.6;FX.push({k:'spr',set:'hrift',x,y:y+e.h*.45,w:Math.min(60,e.w*1.2),t:0,life:.6,bot:1,under:1});
  if(!ED[t].elite){e.elite=1;e.hp*=1.8;e.max=e.hp;e.dmg*=1.25;e.xpm=(e.xpm||1)*3;if(!G.noTr)try{rollTraits(e)}catch(_){}}});
 sfx('boss');addShake(3,.3);F.wT=G.t;rlEv('성채 수비대 '+w+'파')}
function fortUpd(dt){const F=FORT;if(!F||F.map!==G.map||P.dead)return;const o=F.o,inn=fortIn(P.x,P.y,-6);if(o.st===1||o.st===2)G.evBusy=Math.max(G.evBusy||0,G.t+10);
 if(o.st===0&&inn){o.st=1;F.t0=G.t;saveXP();TX.push({x:F.x,y:F.y-70,v:'폐허 성채 · 수비대가 깨어난다!',t:0,col:'#ffb060',crit:true});fortSpawn(1)}
 else if((o.st===1||o.st===2)&&!E.some(e=>!e.dead&&e.fort===o.st)){if(o.st===1){o.st=2;fortSpawn(2)}else{o.st=5;F.sh.lock=false;saveXP();const T=Math.round(G.t-(F.t0||G.t));toast('🏰 성채를 되찾았다!<br><small>안쪽 성소가 깨어났다 · 축복 하나를 고르자</small>',2600);sfx('evo');rlEv('성채 탈환 '+T+'초')}}
 else if(o.st===5&&Math.hypot(P.x-F.sh.x,P.y-F.sh.y)<24&&!G.fbOpen)fortPick();
 /* 바깥 몬스터는 문으로 들어온다 */
 if(inn&&(o.st===1||o.st===2||o.st===5)){F.pt=(F.pt||0)-dt;if(F.pt<=0){F.pt=.5;for(const e of E){if(e.dead||e.fort||e.d.boss||e.fly||fortIn(e.x,e.y,-4)||!fortIn(e.x,e.y,160))continue;if(Math.abs(e.x-F.gate.x)<26&&e.y>F.gate.y-10)continue;e.wpx=F.gate.x+(e.x<F.gate.x?-6:6);e.wpy=F.gate.y+14;e.wpT=.6}}}}
function fortPick(){G.fbOpen=1;G.paused=true;const el=document.createElement('div');el.id='fortPick';el.style.cssText='position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;background:rgba(10,6,4,.72);font-family:inherit;color:#ffe9c0';
 el.innerHTML='<div style="font-size:18px;font-weight:700;margin-bottom:4px">🏰 성채의 축복</div><div style="font-size:12px;opacity:.8;margin-bottom:6px">이번 사냥이 끝날 때까지 하나를 고른다</div>'+Object.entries(FBL).map(([k,v])=>`<button data-k="${k}" style="width:240px;padding:12px;border-radius:10px;border:1px solid #c89040;background:#2a1a10;color:#ffe9c0;font-size:15px">${v[1]} ${v[0]}</button>`).join('');
 el.onclick=ev=>{const k=ev.target&&ev.target.dataset&&ev.target.dataset.k;if(!k)return;el.remove();G.fbOpen=0;G.paused=false;P.fbl=k;recalc();const F=FORT;F.o.st=6;F.sh.st=1;F.sh.ut=G.t;saveXP();sfx('evo');ring(P.x,P.y,4,44,'#ffc060',.5,3);toast(`${FBL[k][1]} 성채의 축복: ${FBL[k][0]}<br><small>이번 사냥 동안 계속</small>`,2400);rlEv('성채 축복: '+FBL[k][0])};document.body.appendChild(el)}
function genXP(){""")
    # 축복은 recalc 끝에 얹는다
    s.ast();a,b=s.F['recalc'];f=s.t[a:b];assert f.endswith('}')
    s.t=s.t[:a]+f[:-1]+";if(P.fbl==='atk'){P.pa*=1.15;P.ma*=1.15}else if(P.fbl==='spd')P.spd*=1.12;else if(P.fbl==='crit')P.crit+=.08}"+s.t[b:]
