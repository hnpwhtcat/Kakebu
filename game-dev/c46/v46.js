/* ==== v12.46 (HAN 01-02 13:56~14:07): 사신의 돌격 4/6/8타 · 돌격 게이지 · 마무리 일격 (데스나이트만) ==== */
function lgSeq(l){const b=l<2?['pierce','slam']:l<4?['pierce','back','slam']:['pierce','back','spin','slam'];return b.concat(b)}
function fg46Add(){if(!(P.dkT>0))return;P.fg46=Math.min(5,(P.fg46||0)+1)}
/* 돌격 버튼 위 점 5개 · 가득 차고 돌격이 쿨타임이면 버튼이 '마무리'로 */
function fg46Ui(b){let d=b._fg;if(!d){if(!document.getElementById('fg46css')){const st=document.createElement('style');st.id='fg46css';st.textContent='.fg46{position:absolute;left:0;right:0;bottom:2px;display:flex;justify-content:center;gap:2px;pointer-events:none;z-index:3}.fg46 i{width:5px;height:5px;border-radius:50%;background:rgba(0,0,0,.6);box-shadow:0 0 0 1px #c84050}.fg46 i.on{background:#ff3850}.fin46{outline:2px solid #ff3850;outline-offset:-2px}';document.head.appendChild(st)}
  d=b._fg=document.createElement('div');d.className='fg46';d.innerHTML='<i></i><i></i><i></i><i></i><i></i>';b.appendChild(d)}
 const on=P.dkT>0;d.style.display=on?'flex':'none';const n=Math.floor(P.fg46||0);if(d._n!==n){d._n=n;[...d.children].forEach((x,i)=>x.classList.toggle('on',i<n))}
 const rd=fn46Can(1);if(b._f46!==rd){b._f46=rd;b.classList.toggle('fin46',rd);b.querySelector('.lb').textContent=rd?'마무리':SK.lunge.n}
 if(rd){b.querySelector('.cd').style.background='none';b.querySelector('.ct').textContent='';b.classList.remove('nomp')}}
function fn46Tg(){let best=null,bv=-1;for(const e of E){if(e.dead||e.spawnT>0||e.air||e.bur||e.rkW||e.d.stat||e.illu||e.csPy!=null)continue;const d=Math.hypot(e.x-P.x,e.y-P.y);if(d>120)continue;const v=(e.d.boss?3:(e.d.elite||e.elite)?2:1)*1000-d;if(v>bv){bv=v;best=e}}return best}
function fn46Can(ui){return P.dkT>0&&!P.dead&&(P.fg46||0)>=5&&!(P.lgc&&P.lgc.until>G.t)&&(P[CHG.lunge.cd]||0)>0&&!P.fn46&&!P.lng&&!P.jmp&&(ui||!!fn46Tg())}
const FN46T=[.09,.11,.09,.13,.06,.3,.14,.09,.08,.13,.5];let FX46=[];
function fn46Dmg(){return skBase()*lsM()*1.3*.6}
function fn46Start(){const e=fn46Tg();if(!e)return;P.fg46=0;const bk=e.x-(e.f||1)*(e.r+12),by=e.y+1;P.fn46={t:0,e,i:null,st:'v',x:bk,y:by,sx:P.x,sy:P.y};P.cloakT=Math.max(P.cloakT||0,.15);P.inv=Math.max(P.inv||0,2);snd('dash_roll',.4);
 if(!e.d.boss){e.stunT=Math.max(e.stunT||0,2);e.act=null;e.kx=e.ky=0}else if(!e.bwOn&&!(e.act&&!e.hitDone&&e.hitAt>.6)){e.tgH=Math.max(e.tgH||0,1.9);e.act=null}}
function fn46Tick(dt){const F=P.fn46;if(!F){if(FX46.length){for(const f of FX46)f.t+=dt;FX46=FX46.filter(f=>f.t<f.L)}return}F.t+=dt;for(const f of FX46)f.t+=dt;FX46=FX46.filter(f=>f.t<f.L);
 const e=F.e;P.inv=Math.max(P.inv||0,.2);P.moving=false;P.kx=P.ky=0;P.atkT=9;P.slT=9;
 if(F.st==='v'){P.x=F.sx;P.y=F.sy;if(F.t>=.15){F.st='a';F.t=0;if(e&&!e.dead){F.x=e.x-(e.f||1)*(e.r+12);F.y=e.y+1}const q={x:F.x,y:F.y};for(let i=0;i<4;i++)obstPush(q,6);F.x=q.x;F.y=q.y;P.f=e&&!e.dead?(e.x<F.x?-1:1):P.f}return}
 P.x=F.x;P.y=F.y;if(e&&!e.dead){if(!e.d.boss){e.stunT=Math.max(e.stunT||0,.3);e.kx=e.ky=0}P.f=e.x<P.x?-1:1}
 let acc=0,i=0;for(;i<FN46T.length;i++){if(F.t<acc+FN46T[i])break;acc+=FN46T[i]}if(i>=FN46T.length){P.fn46=null;P.atkT=0;P.slT=0;return}F.i=i;
 if(i>=4&&!F.imp){F.imp=1;snd('bone_spear',.35);if(e&&!e.dead)FX46.push({k:2,x:e.x,y:e.y-e.h*.45,t:0,L:.3})}
 if(i===5&&!F.zm){F.zm=1;P.zIn=Math.max(P.zIn||0,.35);G.hs=Math.max(G.hs||0,.06)}
 if(i>=6&&!F.hit){F.hit=1;if(e&&!e.dead){const wasB=!!e.d.boss;(SRC='lunge',hitE)(e,fn46Dmg()*bfac(e),P.x,P.y,60);FX46.push({k:0,x:e.x,y:e.y-e.h*.45,t:0,L:.36,f:P.f});if(e.dead){P.fg46=2.5;lungeKill(e)}}addShake(6,.3);G.flash=Math.max(G.flash||0,.12);snd('blood_splat',.6);snd('impact_c',.6)}}
function fn46Draw(cx,cy){if(!FX46.length||!ASSET.gv44)return;const S=GV44.sl;for(const f of FX46){const n=f.k+(f.t/f.L>.5?1:0),q=S[n];if(!q)continue;const w=f.k===0?70:46,s=w/q[2];lc.save();lc.globalAlpha=Math.min(1,2*(1-f.t/f.L));lc.translate(RP(f.x-cx),RP(f.y-cy));if(f.f<0)lc.scale(-1,1);lc.drawImage(ASSET.gv44,q[0],q[1],q[2],q[3],-q[2]*s/2,-q[3]*s/2,q[2]*s,q[3]*s);lc.restore()}}
function fn46Frames(){if(typeof DKW==='undefined'||!GV44.fin)return;for(const p in DKW)GV44.fin.forEach((f,i)=>{DKW[p]['fin'+i]=f})}
