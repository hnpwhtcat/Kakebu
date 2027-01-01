/* ==== v12.41 (HAN 01-01 19:23~19:53): 연속 처치 · 빈틈 채우기 · 아가리/수확 번갈아 ==== */
/* ---- A. 콤보: 처치 +1 (처형 +2), 20까지 하나당 공격 +0.5% · 공속 +1% · 이속 +1% · 5초 안에 못 이으면 절반(20까지 기준), 또 5초마다 절반 ·
   맞으면 -1 (0.5초에 한 번) · 보스·일기토·용사를 때리는 동안은 안 끊김 · 변신이 끝나도 절반 남김 */
function cbQ(){return Math.min(20,P.comboN||0)}
function cb41Set(n){n=Math.max(0,n|0);const q0=cbQ();P.comboN=n;if(cbQ()!==q0)recalc()}
function cb41Kill(e){const nw=G.t;cb41Set((P.comboN||0)+(e.execd?2:1));P.lastKill=nw;G.maxCombo=Math.max(G.maxCombo||0,P.comboN);G.cbS=(G.cbS||0)+P.comboN;G.cbK=(G.cbK||0)+1}
function cb41Tick(){if(!(P.comboN>0)||G.over)return;if(G.t-(P.lastKill||-9)<5)return;if(G.t-(P.cbBoss||-9)<1){P.lastKill=G.t;return}cb41Set(Math.floor(cbQ()/2));P.lastKill=G.t}
function cb41Hit(){if(P.comboN>0&&!(P.cbHT>G.t)){P.cbHT=G.t+.5;cb41Set(P.comboN-1)}}
/* ---- B. 빈틈 채우기: 화면 13마리(후반 10), 늘어난 만큼은 약한 잡몹 · 주변에 3마리 이하면 2초 안에 가는 쪽에서 작은 무리 ---- */
function wpk41(L){const P0=L.filter(a=>ED[a[0]]&&PLAIN39[a[0]]);return P0.length?wpickE(P0):wpick39(L)}
function wk41(w){if(!PLAIN39[w.type]||w.d.elite||w.elite)return;w.x41=1;w.hp*=.5;w.max=w.hp;w.xpm=(w.xpm||1)*.6;w.mg=(w.mg||1)*.6}
function pk41(){if(!G||G.over||G.test||G.cast||CK||G.hd||DU||HPV||(G.boss&&!G.boss.dead)||G.intro||TER||evBlocked()||(G.mt||0)<20){G.pk41D=0;return}
 let n=0;for(const e of E)if(!e.dead&&e.spawnT<=0&&!e.d.stat&&Math.hypot(e.x-P.x,e.y-P.y)<170)n++;if(n>3){G.pk41D=0;return}
 if(!G.pk41D){G.pk41D=G.t+rand(1,1.8);return}if(G.t<G.pk41D)return;G.pk41D=0;const room=nCap()-nCnt();if(room<=0)return;
 let dx=P.moving?P.ax:(P.f||1),dy=P.moving?P.ay:0;const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;const cx=P.x+dx*(VW*.5+30),cy=P.y+dy*(VH*.5+30);const L=mapWaves()[Math.min(10,Math.floor((G.mt||0)/60))]||[];G.pk41N=(G.pk41N||0)+1;
 for(let i=0,m=Math.min(room,ri(3,5));i<m;i++){const xw=nCnt()>=(lateOn()?8:10),t=xw?wpk41(L):wpick39(L);if(!ED[t]||ED[t].elite)continue;const w=spawnE(t,cx+rand(-24,24),cy+rand(-20,20));if(w){w.og='i';if(xw)wk41(w);else tr39(w)}}}
/* ---- C. 원혼의 아가리 / 수확: 지난 판에 배운 쪽은 이번 판에 안 나옴 (저장 없으면 아가리부터) ---- */
function sk41B(){if(!G||G.test)return null;if(G.skB41==null)G.skB41=SAVE.skA41==='maw'?'maw':'scythe';return G.skB41}
function sk41Tick(){for(const k of ['maw','scythe'])if(P.subs[k]&&SAVE.skA41!==k&&!G.test){SAVE.skA41=k;try{save()}catch(_){}}}
