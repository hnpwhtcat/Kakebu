/* ==== v12.47.2 (HAN 01-02 16:19~16:36): 보스가 주인공을 덮던 것 · 잡몹 떼 줄임 · 파괴의 길 돌격 +1 · 설정 세 묶음(세트·적·나) + 공격 예고 시간 ==== */
/* ---- 설정: 예전 적 설정(몬스터 수·체력·공격력·속도·정예·보스)은 v12.47.1의 HAN 기준값으로 고정하고, 새 설정은 그걸 100%로 본다 ---- */
const FX47={ehp:120,edmg:120,eldmg:130,bhp:190,bdmg:120,dens:100,esp:100,elr:100};
const D47={mhp:100,mdm:100,ehp2:100,edm2:100,dhp:100,ddm:100,bhp2:100,bdm2:100,wtm:100,setN:0,folN:3,rst:5};
const N47={setN:'동시 세트 수',folN:'세트 부하 수',rst:'세트 사이 쉬는 시간',mdm:'잡몹 공격력',mhp:'잡몹 체력',edm2:'정예 공격력',ehp2:'정예 체력',ddm:'일기토 공격력',dhp:'일기토 체력',bdm2:'보스 공격력',bhp2:'보스 체력',wtm:'공격 예고 시간',xpm:'경험치'};
function S47(k){if(k in D47){const o=SAVE.st47;return o&&o[k]!=null?o[k]:D47[k]}return SR(k)}
function F47(k,v){return k==='setN'?(v?v+'개':'자동'):k==='folN'?v+'마리':k==='rst'?v+'초':v+'%'}
function rec47(){const o=[];for(const k in N47){const v=S47(k),d=k in D47?D47[k]:100;if(v!==d)o.push(N47[k]+' '+F47(k,v))}return o}
function rm47(s,L,mul){if(!s||s.folN==null)return;const a=(n,f)=>{L.push([n,f]);mul(f)};
 if(s.setN)a('동시 세트 '+s.setN+'개',{1:.92,2:1.12,3:1.3}[s.setN]||1);if(s.folN!==3)a('세트 부하 '+s.folN+'마리',Math.pow(s.folN/3,.3));if(s.rst!==5)a('세트 사이 '+s.rst+'초',Math.pow(5/Math.max(1,s.rst),.05))}
/* 적 종류별 배율 (잡몹·정예·일기토·보스) */
function cat47(e){const d=e.d||{};return d.boss?'b':(d.duel||d.hero)?'d':(d.elite||e.elite)?'e':'m'}
const HK47={m:'mhp',e:'ehp2',d:'dhp',b:'bhp2'},DK47={m:'mdm',e:'edm2',d:'ddm',b:'bdm2'};
function st47D(e){return S47(DK47[cat47(e)])/100}
function st47(e){if(!e||!e.d)return;const c=cat47(e),h=S47(HK47[c])/100,m=S47(DK47[c])/100;e.hp*=h;e.max*=h;e.dmg*=m}
function st47P(e){const h=S47('ehp2')/S47('mhp'),m=S47('edm2')/S47('mdm');e.hp*=h;e.max=e.hp;e.dmg*=m;if(e.dk45)e.dk45*=m}
/* 세트 수 */
function st47N(two){const n=S47('setN');return n?n:(two?2:1)}
function st47Cap(){const f=S47('folN')+1;return Math.max(8,st47N(1)*f)}
/* ---- 설정 화면 ---- */
function st47Ui(db){if(!document.getElementById('d47css')){const st=document.createElement('style');st.id='d47css';st.textContent='.d47h{margin:10px 0 2px;font-weight:700;color:#ffd890;font-size:13px}.drow.d47{gap:3px}.drow.d47 i{font-style:normal;font-size:11px;opacity:.7;margin-left:4px}.drow.d47 b{width:40px}.drow.d47 button{width:28px}.drow.d47s button{width:44px}.drow.d47s button.on{background:#c8a050;color:#000}.drow.d47 span{white-space:nowrap;flex:1 0 auto}.drow.d47 i{white-space:nowrap}.drow.d47 b{width:38px}';document.head.appendChild(st)}
 const H=t=>{const h=document.createElement('div');h.className='d47h';h.textContent=t;db.appendChild(h)};
 const sv=(k,v)=>{if(k in D47){SAVE.st47=SAVE.st47||{};SAVE.st47[k]=v}else SAVE[k]=v;save();renderToggles()};
 const step=(n,k,lo,hi,st,fmt,df)=>{const v=k in D47?S47(k):(SAVE[k]==null?df:SAVE[k]),row=document.createElement('div');row.className='drow';row.innerHTML=`<span>${n}</span><button>◀</button><b>${fmt(v)}</b><button>▶</button>`;const [m,p]=row.querySelectorAll('button');m.onclick=()=>sv(k,Math.max(lo,v-st));p.onclick=()=>sv(k,Math.min(hi,v+st));db.appendChild(row)};
 H('⚔️ 세트');{const row=document.createElement('div');row.className='drow d47s';row.innerHTML='<span>동시 세트 수</span>';[['자동',0],['1',1],['2',2],['3',3]].forEach(([n,v])=>{const b=document.createElement('button');b.textContent=n;if(S47('setN')===v)b.className='on';b.onclick=()=>sv('setN',v);row.appendChild(b)});db.appendChild(row)}
 step('부하 수','folN',1,6,1,v=>v+'마리');step('세트 사이 쉬는 시간','rst',0,15,1,v=>v+'초');
 H('👹 적');for(const [n,a,h] of [['잡몹','mdm','mhp'],['정예','edm2','ehp2'],['일기토','ddm','dhp'],['보스','bdm2','bhp2']]){const row=document.createElement('div');row.className='drow d47';row.innerHTML=`<span>${n}</span><i>공격</i><button>◀</button><b>${S47(a)}%</b><button>▶</button><i>체력</i><button>◀</button><b>${S47(h)}%</b><button>▶</button>`;const B=row.querySelectorAll('button');B[0].onclick=()=>sv(a,Math.max(50,S47(a)-10));B[1].onclick=()=>sv(a,Math.min(300,S47(a)+10));B[2].onclick=()=>sv(h,Math.max(50,S47(h)-10));B[3].onclick=()=>sv(h,Math.min(300,S47(h)+10));db.appendChild(row)}
 step('공격 예고 시간','wtm',50,150,10,v=>v+'%');
 H('🛡️ 나');step('체력 물약 드롭','potm',0,300,10,v=>v+'%',100);step('피격 후 무적','ifr',2,10,1,v=>(v/10).toFixed(1)+'초',3);step('경험치','xpm',50,300,10,v=>v+'%',100);
 {const row=document.createElement('div');row.className='drow';row.innerHTML='<span></span><button style="width:auto;padding:0 12px">기본값으로</button>';row.querySelector('button').onclick=()=>{SAVE.st47={};SAVE.potm=100;SAVE.ifr=3;SAVE.xpm=100;save();renderToggles()};db.appendChild(row)}
 const h=document.createElement('div');h.className='d47h';h.textContent='⚙️ 기타';db.appendChild(h)}
/* ---- 공격 예고 시간: 예고가 떠 있는 동안 그 적의 시간(준비 동작)과 경고 표시를 같은 배율로. 잡몹·정예는 v12.47.1의 15% 단축 위에 곱함 ---- */
function wu47(e){if(!e||!e.d||!e.w45||e.stunT>0||e.frozen>0)return 1;const K=(e.d.boss||e.d.duel||e.d.hero?1:1/.85)*100/S47('wtm');if(K===1)return 1;return G.t-e.w45.t<e.w45.L/K?K:1}
/* ---- 보스: 내 스킬 이펙트 위에 다시 그릴 때, 주인공이 보스 앞이면 주인공도 다시 위에, 뒤면 흐리게 비침 ---- */
function ov47(o){const py=P.y+9;return Math.abs(P.x-o.x)<(o.w||o.r*2)*.45+10&&py-50<o.y+o.h*.42&&py>o.y-o.h*.55}
function gh47Pl(a){const src=lc.canvas,W=src.width,H=src.height;if(!C47)C47=document.createElement('canvas');if(C47.width!==W||C47.height!==H){C47.width=W;C47.height=H}
 const c=C47.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W,H);c.setTransform(lc.getTransform());c.imageSmoothingEnabled=false;const o0=lc;lc=c;try{drawKnight0()}catch(_){}finally{lc=o0}lc.save();lc.setTransform(1,0,0,1,0,0);lc.globalAlpha=a;lc.drawImage(C47,0,0);lc.restore()}
function bt47(e){if(!G||P.dead||G.suck||G.intro||TER||!ov47(e))return;if(P.y+9>=sortY(e)){gh47Pl(1);G.bt47F=(G.bt47F||0)+1}else{gh47Pl(.38);G.bt47B=(G.bt47B||0)+1}}
