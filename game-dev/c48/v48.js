/* ==== v12.48 (HAN 01-02 16:42~16:48): 처음부터 데스나이트 · 죽음의 기운 · 해골 모습 · 경고 범위·투명도 ====
   데스나이트 동작(P.dkT>0)은 늘 켜 두고, 죽음의 기운(P.db48, 0~100)이 0이 되면 모습만 해골(P.sk48)로 바뀜.
   맞아서 잃은 체력 200 = 100% (경고 공격 2배, 영혼 저당 빚은 안 셈, 물약으로는 안 참). 해골일 때는 두 배로 참, 정예 처치면 바로 데스나이트. */
const DB48={drain:.5,back:2,exec:2,elite:25,plain:.15,plainCap:2,intr:8,fin:10,ctl:.8,ctlCap:6,cb:8,boss:1.5,bossCap:15,low:30},DKK48=30;
function db48On(){return !!(G&&P&&!G.test)}
function db48Add(v,src){if(!db48On()||!(v>0)||P.dead)return;if(P.sk48)v*=2;const o=P.db48;P.db48=Math.min(100,(P.db48||0)+v);const g=P.db48-o;if(g>0){G.db48S=G.db48S||{};G.db48S[src]=(G.db48S[src]||0)+g}if(P.sk48&&P.db48>=100)dk48Back()}
function db48Hurt(d,tel){if(!db48On()||P.sk48||!(d>0))return;if(P.csDkL&&G.boss&&!G.boss.dead)return;const v=d*DB48.drain*(tel?2:1)*(P.hpW?.85:1);P.db48=Math.max(0,(P.db48==null?100:P.db48)-v);G.db48L=(G.db48L||0)+v;if(P.db48<=0)dk48Break()}
function db48Fill(){if(!db48On())return;P.db48=100;if(P.sk48)dk48Back()}
function dk48Break(){P.sk48=1;P.db48=0;G.b48N=(G.b48N||0)+1;P.inv=Math.max(P.inv||0,1.5);try{recalc()}catch(_){}
 for(const e of E){if(e.dead||e.d.boss||e.d.stat||e.spawnT>0)continue;const dx=e.x-P.x,dy=e.y-P.y,d=Math.hypot(dx,dy)||1;if(d>90)continue;e.kx=dx/d*220;e.ky=dy/d*180;if(!e.d.duel)e.stunT=Math.max(e.stunT||0,.4)}
 addShake(5,.35);sfx('boom');snd('bone_break',.8);part(P.x,P.y-8,'#9aa0a8',22,70,.6);part(P.x,P.y-8,'#3a1020',12,50,.5);ring(P.x,P.y,3,70,'#c01828',.5,3);
 TX.push({x:P.x,y:P.y-34,v:'갑옷이 부서졌다!',t:0,col:'#c0a0b0',crit:true});rlEv('갑옷 부서짐 ('+(G.b48N)+'번째)')}
function dk48Back(){P.sk48=0;P.db48=100;G.dk48R=(G.dk48R||0)+1;if(G.dk48R>=4)SAVE.dk5=1;try{recalc()}catch(_){}P.dkFx={t:0};P.inv=Math.max(P.inv||0,.5);if(!snd('dk_transform',.7))snd('skDk',.8);addShake(3,.25);
 TX.push({x:P.x,y:P.y-36,v:'데스나이트!',t:0,col:'#ff4050',crit:true});ring(P.x,P.y,3,60,'#c01828',.5,3);rlEv('데스나이트로 돌아옴')}
function db48Tick(dt){if(!db48On())return;
 if(!G.d48){G.d48=1;P.s2un=true;P.bare=false;P.riseT=0;P.db48=100;P.sk48=0;G.b48N=0;G.sk48T=0;G.dk48T=0;G.db48S={};P.dkRdy=0;P.awkG=0;startDK();P.dkFlt=null;P.dkT=DKK48;P.dkDur=DKK48;P.dkVs=1}
 if(P.dead)return;
 if(!(P.dkT>0)&&!P.bare&&!(P.riseT>0)){P.dkT=DKK48;P.dkVs=1;P.dkFx={t:0}}
 if(P.dkT>DKK48+.001)db48Add((P.dkT-DKK48)*1,'기타');P.dkT=DKK48;P.dkDur=DKK48;
 if((P.awkG||0)>0){db48Add(P.awkG*.5,'기타');P.awkG=0}P.dkRdy=0;
 if(P.sk48)G.sk48T+=dt;else G.dk48T+=dt;
 const low=!P.sk48&&P.db48<DB48.low;let el=document.getElementById('db48E');if(!el){el=document.createElement('div');el.id='db48E';el.style.cssText='position:fixed;inset:0;pointer-events:none;z-index:60;box-shadow:inset 0 0 70px 18px rgba(200,16,28,.75);opacity:0';document.body.appendChild(el);}
 document.body.classList.add('db48');const op=low?.6+.15*Math.sin(G.t*4):0;if(el._o!==op){el._o=op;el.style.opacity=op.toFixed(2)}}
/* 채우는 방법 */
function k48(e){if(!db48On()||e._kl||e.illu||e.noxp&&!(e.d.elite||e.elite))return;const d=e.d||{};
 if((d.elite||e.elite)&&!d.boss){if(P.sk48)dk48Back();else db48Add(DB48.elite,'정예 처치')}
 if(SRC==='execute')db48Add(DB48.exec,'처형');
 if(P.fn46&&P.fn46.e===e&&P.main==='f')db48Add(DB48.fin,'마무리 처치');
 if(SRC==='cburst'&&P.main==='x')db48Add(DB48.cb,'저주 폭발 처치')}
function cp48(k,v,cap){const s=Math.floor(G.t);if(!G.cp48||G.cp48.s!==s)G.cp48={s};const u=G.cp48[k]||0,a=Math.min(v,cap-u);if(a>0){G.cp48[k]=u+a;return a}return 0}
function h48(e,w,b,s){if(!db48On()||!e||!e.d||e.d.stat||e.illu)return;
 if(b&&!(e.b48T>G.t)&&(s!=='lunge'||bk47(e))){e.b48T=G.t+2;db48Add(DB48.back,'등 치기')}
 if(s==='lunge'&&w&&!e.d.boss&&(!P.main||P.main==='f'))db48Add(DB48.intr,'공격 끊기');
 if(P.main==='c'&&(e.frozen>0||(e.stunT>0&&!e.d.boss)||e.dragged||e.cslT>G.t&&e.cslS>=.3))db48Add(cp48('c',DB48.ctl,DB48.ctlCap),'멈춘 적 치기');
 if(s==='atk')db48Add(cp48('p',DB48.plain,DB48.plainCap),'기본 공격');
 if(e.d.boss&&op39On(e)){const k=e.op39T||e.brkT||0;if(e.o48k!==k){e.o48k=k;e.o48=0}const a=Math.min(DB48.boss,DB48.bossCap-(e.o48||0));if(a>0){e.o48=(e.o48||0)+a;db48Add(a,'보스 빈틈')}}}
function db48Src(){const S=G.db48S||{};return Object.entries(S).sort((a,b)=>b[1]-a[1]).map(x=>x[0]+' '+Math.round(x[1])+'%').join(', ')||'-'}
/* ---- 경고 범위: 잡몹 +30%, 정예 +20% (보스 그대로). 늘어난 테두리 안쪽 고리에 서 있으면 그 적의 공격이 맞은 것으로 침 ---- */
function ws48(){const e=LACT&&LACT.t===G.t?LACT.e:null;if(!e||!e.d||e.d.boss||e.d.duel||e.d.hero)return 1;return (e.d.elite||e.elite)?1.2:1.3}
function in48(w,k){const ox=P.x-w.x,oy=P.y+8-w.y;if(w.k==='c')return Math.hypot(ox,oy/.6)<w.r*k+2;const a=w.a||0,c=Math.cos(a),s=Math.sin(a),al=ox*c+oy*s,pp=Math.abs(-ox*s+oy*c);if(w.k==='l')return al>-6&&al<w.L*k&&pp<w.w*k+2;return Math.hypot(ox,oy)<w.L*k&&Math.abs(angDiff(Math.atan2(oy,ox),a))<(w.sp||.5)+.04}
let Q48=[];
function wf48(){if(!G||G.over)return;for(const w of WARN){if(!(w.s48>1)||w.f48||w.hold||w.t<w.life||w.t>w.life+.25)continue;w.f48=1;const e=w.ow2||w.own;if(!e||e.dead||e.stunT>0||e.frozen>0||!e.d)continue;if(in48(w,1)&&!in48(w,1/w.s48))Q48.push({e,t:G.t+.12,t0:G.t})}
 if(!Q48.length)return;Q48=Q48.filter(q=>{if(G.t<q.t)return true;const e=q.e;if(!e.dead&&!(e.h48>=q.t0-.4)&&P.dashT<=0&&P.angel<=0&&!P.dead){G.w48N=(G.w48N||0)+1;hurtP(e.dmg,false,e)}return false})}
