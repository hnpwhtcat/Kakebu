/* ==== v12.48.1 (HAN 01-02 17:29~17:30): 대시가 안 차던 것 · 죽음의 기운 긴 막대 ==== */
/* 죽음의 기운 막대: 체력 바 바로 밑 (왼쪽 해골 숫자는 그대로) · 보라 / 30% 아래 붉게 깜빡 / 해골일 때 뼈색으로 다시 참 */
function db48Bar(){const row=document.getElementById('hpRow');if(!row||!P||!G)return;let r=document.getElementById('dbRow');
 if(!r){const st=document.createElement('style');st.textContent='#dbRow{display:flex;align-items:center;gap:4px;margin-top:2px}#dbTop{position:relative;flex:1;height:5px;background:rgba(0,0,0,.55);border:1px solid #000;border-radius:3px;overflow:hidden}#dbTf{position:absolute;top:0;bottom:0;left:0;background:#9a5cff}#dbRow.dblow #dbTf{background:#ff3a5a}#dbRow.dbsk #dbTf{background:#d8ccb0}#dbTt{font-size:10px;line-height:1;color:#d8c8ff;min-width:44px;text-align:right}#dbRow.dblow #dbTt{color:#ff8a9a}#dbRow.dbsk #dbTt{color:#e8dcc0}';document.head.appendChild(st);
  r=document.createElement('div');r.id='dbRow';r.innerHTML='<div id="dbTop"><i id="dbTf"></i></div><b id="dbTt" class="ol"></b>';row.insertAdjacentElement('afterend',r)}
 const on=!G.test&&P.db48!=null;if(r._on!==on){r._on=on;r.style.display=on?'flex':'none'}if(!on)return;
 const v=Math.max(0,Math.min(100,P.db48)),sk=!!P.sk48,low=!sk&&v<30;r.classList.toggle('dbsk',sk);r.classList.toggle('dblow',low);
 const f=document.getElementById('dbTf'),w=v.toFixed(1)+'%';if(f._w!==w){f._w=w;f.style.width=w}f.style.opacity=low?(.6+.4*Math.abs(Math.sin(G.t*5))).toFixed(2):'1';
 const t=(sk?'🦴 ':'💀 ')+Math.round(v)+'%',T=document.getElementById('dbTt');if(T._t!==t){T._t=t;T.textContent=t}}
