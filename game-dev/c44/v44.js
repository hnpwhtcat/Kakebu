/* ==== v12.44 (2027-01-02): 발런스 및 버그 수정 ====
   1. NaN 가드 (체력/좌표가 NaN이 되면 복구)
   2. 예고 시간 데미지 스케일링 (일반·정예)
   3. 망자의 길 저주 부여 확률 (저주 계열 70% / 다른 계열 40%)
   4. 공성전 일기토 게이지 (기본 +3 / 스킬 +5)
   5. 대기 중인 적 자동공격 금지 */

/* NaN 가드: 체력/좌표 복구 */
function nan44(){
  if(isNaN(P.hp)||P.hp==null){P.hp=P.maxhp||100}
  if(isNaN(P.maxhp)||!P.maxhp){P.maxhp=100}
  if(isNaN(P.x))P.x=0; if(isNaN(P.y))P.y=0;
  for(const e of E){
    if(!e||e.dead)continue;
    if(isNaN(e.hp)||e.hp==null){e.hp=e.max||1}
    if(isNaN(e.max)||!e.max){e.max=e.hp||1}
    if(isNaN(e.x))e.x=P.x; if(isNaN(e.y))e.y=P.y;
  }
}

/* 예고 시간 데미지 배율 (일반·정예만) */
function tg44M(w){
  if(!w||!w.own)return 1;
  const e=w.own;
  if(e.d&&(e.d.boss||e.d.duel||e.d.hero||e.illu))return 1;
  const t=w.life||0;
  if(t<=.7)return 1;
  if(t<=1.0)return 1.35;
  return 1.7;
}

/* 망자의 길 저주 확률 */
function cx44P(){
  return (FAM&&FAM.main==='x')?.7:.4;
}

/* 공성전 일기토 게이지 */
function cs44Gain(src){
  if(!G.cs||G.cs<1)return;
  if(src==='atk')awkGain(3);
  else if(SK[src]&&SK[src].t==='b')awkGain(5);
}

/* 대기 중 적 자동공격 차단 */
function rk44Skip(e){
  return !!(e&&e.rkW);
}
