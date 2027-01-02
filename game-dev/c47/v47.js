/* ==== v12.47 (HAN 01-02 14:47~15:05): 파괴의 길 돌격 게이지 · 몹 줄이고 단단하게 · 새 세트 셋(보호·기습·의식) · 마무리 그림·적 NaN ==== */
/* ---- A. 적 피해가 숫자가 아니면 문에서 막고 어떤 기술인지 기록 ---- */
function nan47(src,e){G.nan47=(G.nan47||0)+1;if(G.nan47<=4)rlEv('NaN 피해 막음: '+(src||'?')+' → '+(e&&e.d&&e.d.name||'?'))}
/* ---- B. 파괴의 길: 파괴가 주력이면 돌격 쿨 절반·마나 없음·한 타 -25%, 플레임 슬래시 2 · 산사태 3 · 마무리 5 게이지 ---- */
const GC47={flame:2,landslide:3};
function pz47(){return !!(P&&P.main==='f')}
function fg46Add(){const pz=pz47();if(!(P.dkT>0)&&!pz)return;P.fg46=Math.min(5,(P.fg46||0)+(pz&&P.dkT>0?.5:1))}
function gz47Ok(id){return !pz47()||!GC47[id]||(P.fg46||0)>=GC47[id]}
function gz47Msg(){if(G.gz47T>G.t)return;G.gz47T=G.t+1;TX.push({x:P.x,y:P.y-34,v:'돌격 게이지 부족',t:0,col:'#ff8a8a',sm:1})}
function gz47Use(id){if(!pz47()||!GC47[id])return true;if((P.fg46||0)<GC47[id]){gz47Msg();return false}P.fg46-=GC47[id];return true}
function pz47Tick(){if(!pz47()||P.subs.lunge||!G||G.test)return;P.subs.lunge=1;try{recalc()}catch(_){}try{updSkillBtns()}catch(_){}TX.push({x:P.x,y:P.y-40,v:'파괴의 길: 사신의 돌격 Lv1',t:0,col:'#ffb070'})}
function gz47Ui(b,id){if(!pz47()||!GC47[id])return;b.classList.toggle('nomp',(P.fg46||0)<GC47[id])}
/* ---- C·D. 세트: 평소 1세트(진행 60%부터 가끔 2세트), 화면 8마리까지(떼거리 빼고), 정리되면 3초 쉼 · 부하 체력 +40% · 보상 3.2배
   세트 다섯: 돌진 · 원거리 · 보호 · 기습 · 의식, 같은 세트 두 번 연속 없음 ---- */
const SW47={prairie:{chg:3,rit:3,rng:1,grd:1,amb:1},grave:{amb:3,rit:3,chg:1,rng:1,grd:1},ice:{grd:3,rng:3,chg:1,amb:1,rit:1}};
const GD47={prairie:['rshield'],grave:['bshield'],ice:['iknight','rshield']},CS47={prairie:['pShaman'],grave:['pWraith'],ice:['fmage']};
function scr47(){let n=0;for(const e of E)if(!e.dead&&!e.hd39&&!e.d.boss&&!e.minion&&!e.rkW&&!e.noxp&&Math.abs(e.x-P.x)<VW*.6&&Math.abs(e.y-P.y)<VH*.6)n++;return n}
function tel47(){const s=new Set();for(const w of WARN)if(w.own&&!w.own.dead&&w.own.d&&!w.own.d.boss&&w.t<w.life)s.add(w.own);return s.size}
function prom47(e){if(!e||e.d.elite||e.elite)return;e.elite=1;e.hp*=1.8;e.max=e.hp;e.dmg*=1.6;if(e.dk45)e.dk45*=SVe('eldmg')/100;e.xpm=(e.xpm||1)*3}
function s47Rw(w,k){w.k45=k;w.xpm=(w.xpm||1)*k;w.mg=(w.mg||1)*k}
function p47Spawn(){if(S45.g!==G){S45=[];S45.g=G}S45=S45.filter(s45Alive);S45.g=G;if(evBlocked())return;
 if(!S45.length){if(G.s47e==null)G.s47e=G.t;if(G.t<G.s47e+3)return}else G.s47e=null;
 const two=csPct(G.mt||0)>=60&&G.s47two;if(S45.length>=(two?2:1))return;if(S45.length===1&&G.t<(G.s45T||0)+8)return;if(scr47()+4>8)return;
 const min=Math.min(10,Math.floor((G.mt||0)/60)),L=(mapWaves()[min]||[]).filter(a=>ED[a[0]]&&!ED[a[0]].boss&&!ED[a[0]].elite&&!ED[a[0]].stat);if(!L.length)return;
 const TR=L.filter(a=>!PLAIN39[a[0]]),RG=L.filter(a=>s45Rng(ED[a[0]])),M=SW47[G.map]||SW47.prairie,ok={chg:1,rng:RG.length?1:0,grd:(GD47[G.map]||[]).some(t=>ED[t])?1:0,amb:1,rit:(CS47[G.map]||[]).some(t=>ED[t])?1:0};
 const K=Object.keys(M).filter(k=>ok[k]&&k!==G.s47L);let tot=0;for(const k of K)tot+=M[k];let r=Math.random()*tot,kind=K[0];for(const k of K){r-=M[k];if(r<=0){kind=k;break}}
 G.s47L=kind;G.s45N=(G.s45N||0)+1;G.s45T=G.t;G.s47two=Math.random()<.35;G.s47K=G.s47K||{};G.s47K[kind]=(G.s47K[kind]||0)+1;
 const SP=ringPos();let el=null;
 if(kind==='rng'){el=spawnE(wpickE(RG),SP.x,SP.y);prom47(el)}
 else if(kind==='grd'){const t=GD47[G.map].filter(t=>ED[t]);G.elX=1;el=spawnE(t[Math.random()*t.length|0],SP.x,SP.y);G.elX=0;prom47(el);if(el)el.g47={brk:0}}
 else{const t=pickLd&&pickLd();if(t&&ED[t]){G.elX=1;el=spawnE(t,SP.x,SP.y);G.elX=0;if(el&&typeof ldHP==='function')ldHP(el)}}
 if(!el)return;el.og='i';el.s45=1;el.p45=kind==='rng'?'rng':'chg';if(kind==='amb'||kind==='rit')el.p45='chg';el.c45=rand(3,5);s47Rw(el,3.2);
 const S={el,fol:[],t:G.t,kind},roles=kind==='grd'?['side','side','side']:['front','side','side'];
 for(let i=0;i<3;i++){let tp=wpickE(TR.length?TR:L);if(kind==='rit'&&i===2){const c=CS47[G.map].filter(t=>ED[t]);tp=c[0]}const a=Math.random()*6.283,w=spawnE(tp,SP.x+Math.cos(a)*rand(14,26),SP.y+Math.sin(a)*rand(10,20));if(!w)continue;w.og='i';
  const pre=w.hp;tr39(w);w.hp=w.max=(w.tr39&&w.hp>pre?w.hp/1.6:w.hp)*2.52;if(w.type==='ghoul')gh44Mark(w);if(!w.tr39){w.tr39=1;w.dmg*=1.25}
  w.r45=s45Rng(w.d)?'ranged':roles[i];w.sg45=i%2?1:-1;w.set45=S;s47Rw(w,3.2);if(kind==='amb'&&i<2)w.a47={cd:rand(3,5)};if(kind==='rit'&&i===2){w.r45='ranged';w.c47={cd:4}}S.fol.push(w)}
 S45.push(S)}
/* 보호: 정면에서 오는 피해 70% 막음, 등 뒤를 맞거나 정면 승부로 4초 깨짐 */
function g47Hit(e,dmg){const g=e&&!e.dead&&e.g47;if(!g)return dmg;if(g.brk>G.t)return dmg;if(bk40Src(SRC)&&bk40Back(e)){g.brk=G.t+4;TX.push({x:e.x,y:e.y-e.h-8,v:'방패가 깨졌다!',t:0,col:'#ffe08a',sm:1});return dmg}
 if((P.x-e.x)*(e.f||1)>0){if(!(g.tx>G.t)){g.tx=G.t+.8;TX.push({x:e.x,y:e.y-e.h-6,v:'막음',t:0,col:'#cfd8e8',sm:1})}return dmg*.3}return dmg}
/* 기습: 사라졌다가 내 등 뒤에 나타남 (0.5초 바닥 예고, 평소 부하 한 방의 1.5배, 피하면 1초 빈틈) · 의식: 뒤에서 6초 주문, 끊기지 않으면 죽은 부하가 한 번 일어나고 정예가 세짐 */
function s47Tick(dt){if(!G||G.over||!(dt>0))return;pz47Tick();if(!S45.length)return;const tb=tel47()>=2;
 for(const S of S45){for(const w of S.fol){if(w.dead){if(!w.r47d&&S.kind==='rit'){w.r47d=1;(S.dead47=S.dead47||[]).push({t:w.type,x:w.x,y:w.y})}continue}
   if(!w.act&&!(w.stunT>0)&&!(w.tgH>0))for(const k of ['cd2','cd3','sc2'])if(w[k]!=null&&w[k]>0){w[k]-=dt*.5;if(tb&&w[k]<.3)w[k]=.3}
   const A=w.a47;if(A){A.t=(A.t||0)+dt;
    if(!A.st){A.cd-=dt;if(A.cd<=0&&!s45Held(w)&&!P.dead&&!tb&&Math.hypot(P.x-w.x,P.y-w.y)<220){A.st='hide';A.t=0;w.hide=1;w.tgH=1.3;part(w.x,w.y-10,'#6a5a8a',8,30,.4)}}
    else if(A.st==='hide'){w.tgH=Math.max(w.tgH||0,.1);if(A.t>=.8){A.st='warn';A.t=0;A.x=P.x-(P.f||1)*30;A.y=P.y+rand(-6,6);const q={x:A.x,y:A.y};obstPush(q,8);A.x=q.x;A.y=q.y;const W={k:'c',x:A.x,y:A.y+6,r:18,t:0,life:.5,col:'#ff3030',own:w,o39:1,s45:1};WARN.push(W);A.w=W}}
    else if(A.st==='warn'){w.tgH=Math.max(w.tgH||0,.1);if(A.t>=.5){A.st=null;A.cd=rand(6,8);w.hide=0;w.x=A.x;w.y=A.y;w.kx=w.ky=0;w.f=P.x<w.x?-1:1;w.spawnT=0;sfx('slash');
      const inR=Math.hypot(P.x-w.x,P.y-w.y)<w.r+16,dodge=!inR||P.inv>0||P.dashInv>0||P.revT>0;if(!dodge){w.w45=null;hurtP(w.dmg*1.5,false,w)}else{w.tgH=0;w.stunT=Math.max(w.stunT||0,1);TX.push({x:w.x,y:w.y-w.h-6,v:'빈틈!',t:0,col:'#ffe08a',sm:1})}}}}
   const C=w.c47;if(C){if(!C.st){C.cd-=dt;if(C.cd<=0&&!s45Held(w)&&!P.dead){C.st='cast';C.t=0;C.h0=w.hp;C.w={k:'c',x:w.x,y:w.y+4,r:22,t:0,life:6,col:'#a040ff',own:w,o39:1,s45:1};WARN.push(C.w);TX.push({x:w.x,y:w.y-w.h-8,v:'의식이 시작된다!',t:0,col:'#c8a0ff',sm:1})}}
    else if(C.st==='cast'){C.t+=dt;w.tgH=Math.max(w.tgH||0,.1);C.w.x=w.x;C.w.y=w.y+4;const brk=w.stunT>0||w.frozen>0||w.dragged||w.thr||C.h0-w.hp>=w.max*.15;
     if(brk){C.st=null;C.cd=rand(10,13);C.w.t=99;w.tgH=0;TX.push({x:w.x,y:w.y-w.h-8,v:'의식을 끊었다!',t:0,col:'#ffe08a',sm:1});G.rit47B=(G.rit47B||0)+1}
     else if(C.t>=6){C.st='done';C.w.t=99;w.tgH=0;G.rit47D=(G.rit47D||0)+1;TX.push({x:w.x,y:w.y-w.h-8,v:'의식이 끝났다…',t:0,col:'#c8a0ff',sm:1});
      for(const q of (S.dead47||[]).splice(0)){const n=spawnE(q.t,w.x+rand(-20,20),w.y+rand(-14,14));if(!n)continue;n.og='i';n.noxp=1;n.set45=S;n.r45='front';n.sg45=1;n.hp=n.max=n.max*1.6;S.fol.push(n)}
      const el=S.el;if(el&&!el.dead){el.dmg*=1.15;if(el.dk45)el.dk45*=1.15;el.hp=Math.min(el.max*1.2,el.hp+el.max*.2);el.max=Math.max(el.max,el.hp);TX.push({x:el.x,y:el.y-el.h-8,v:'힘이 솟는다',t:0,col:'#ff8ac8',sm:1})}}}}}}}
