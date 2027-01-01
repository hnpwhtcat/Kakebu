/* ==== v12.43 (HAN 01-01 20:43~20:48): 맵 최종 보스 전멸 장판 — 화면 전체가 터지고 안전한 원만 살아남음 ====
   체력 60%에서 한 번, 25%에서 두 번 연속 (두 번째 원은 바로 옮겨감). 모이기 → 어두워지고 원만 밝게 → 2.5초(두 번째 2초) → 터짐(0.6초 판정, 밖이면 최대 체력 50%, 방어·대시 무적 무시, 변신 동작 중은 안전) → 2초 빈틈 */
const WP43=__WP43__,WP43I=new Image();WP43I.src='assets/wp43.webp?v=wp1';
const WPF43={baal:'fire',lich:'ice',fking:'bone'},WR43=55,WAR43=.576;let WP=null;
function wp43Art(e){return WPF43[e.type]||(G.map==='ice'?'ice':G.map==='prairie'?'fire':'bone')}
function wp43Ok(e){return e&&!e.dead&&e===G.boss&&WPF43[e.type]&&!e.illu&&!e.seat&&!e.d.duel&&!e.d.hero&&!CK&&!G.test&&!(BGK&&BGK.b===e)&&!TER&&!G.csCam}
function wp43In(x,y,c){const dx=(x-c.x)/WR43,dy=(y-c.y)/(WR43*WAR43);return dx*dx+dy*dy<=1}
function wp43Free(x,y){if(obstHit(x,y)||obstHit(x+WR43*.7,y)||obstHit(x-WR43*.7,y)||obstHit(x,y+WR43*WAR43*.7)||obstHit(x,y-WR43*WAR43*.7))return false;for(const w of BW){if(w.t>=w.life)continue;const rx=x-w.x,ry=y-w.y;if(Math.abs(rx*w.px+ry*w.py)<w.L/2+WR43&&Math.abs(rx*w.nx+ry*w.ny)<WR43*WAR43+6)return false}return true}
function wp43Pick(fx,fy,dmin,dmax,b,T){const vmax=54*.75*T;for(let i=0;i<120;i++){const a=Math.random()*6.283,d=rand(dmin,dmax);const x=fx+Math.cos(a)*d,y=fy+Math.sin(a)*d;
  if(Math.abs(x-P.x)>VW/2-WR43-4||y-P.y<-VH/2+WR43*WAR43+30||y-P.y>VH/2-WR43*WAR43-70)continue;if(b&&Math.hypot(x-b.x,(y-b.y)/WAR43)<WR43+14)continue;if(!wp43Free(x,y))continue;const dp=Math.hypot(x-P.x,y-P.y);if(dp>vmax||dp<Math.min(dmin,vmax*.85)&&fx===P.x&&fy===P.y)continue;return{x,y}}
 for(let j=0;j<16;j++){const a=j/16*6.283,x=P.x+Math.cos(a)*vmax*.85,y=P.y+Math.sin(a)*vmax*.85*.7;if(Math.abs(x-P.x)>VW/2-WR43-4||y-P.y<-VH/2+WR43*WAR43+30||y-P.y>VH/2-WR43*WAR43-70)continue;if(b&&Math.hypot(x-b.x,(y-b.y)/WAR43)<WR43+14)continue;if(wp43Free(x,y))return{x,y,fb:2}} let ux=P.x-fx,uy=P.y-fy,ul=Math.hypot(ux,uy);if(ul<1){const a=Math.random()*6.283;ux=Math.cos(a);uy=Math.sin(a)*.5;ul=Math.hypot(ux,uy)}const x=P.x+ux/ul*vmax*.85,y=P.y+uy/ul*vmax*.85*.6;return{x:Math.max(P.x-VW/2+WR43+4,Math.min(P.x+VW/2-WR43-4,x)),y:Math.max(P.y-VH/2+WR43*WAR43+30,Math.min(P.y+VH/2-WR43*WAR43-70,y)),fb:1}}
function wp43Tick(dt){if(!G||G.over)return;const b=G.boss;
 if(!WP){if(!wp43Ok(b))return;const h=b.hp/b.max;if(!b.wp60&&h<=.6){b.wp60=1;wp43Go(b,1)}else if(b.wp60&&!b.wp25&&h<=.25&&G.t>(b.wpEnd||0)+3){b.wp25=1;wp43Go(b,2)}return}
 const W=WP;W.t+=dt;if(b)b.tgH=Math.max(b.tgH||0,.1);if(b){b.act=null;b.dfr=null}for(const e of E)if(!e.dead&&e!==b){e.tgH=Math.max(e.tgH||0,.1);e.act=null}
 if(W.st==='go'){if(b&&W.t<.5){const q=W.t/.5;b.x=W.bx0+(W.bx1-W.bx0)*q;b.y=W.by0+(W.by1-W.by0)*q;b.lift=Math.sin(q*Math.PI)*18}else{if(b){b.lift=0;obstPush(b,b.r||10)}W.st='aim';W.t=0;W.c=wp43Pick(P.x,P.y,90,170,b,2.5);W.T=2.5;if(!G.wp43Said){G.wp43Said=1;TX.push({x:P.x,y:P.y-44,v:'빛 안으로!',t:0,col:'#ffe08a',crit:true})}snd('bossC',.5,200)}}
 else if(W.st==='aim'){if(W.t>=W.T){W.st='boom';W.t=0;W.hit=0;wp43Boom()}}
 else if(W.st==='boom'){if(!W.hit&&W.t<=.6&&!wp43In(P.x,P.y,W.c)&&!(P.dkIn>0)&&!P.dead){W.hit=1;const d=Math.round(P.maxhp*.5);P.hp-=d;hpLoss('전멸 장판',d);G.cbT=G.t;G.wpHit=(G.wpHit||0)+1;cb41Hit();addShake(6,.4);TX.push({x:P.x,y:P.y-30,v:'-'+d,t:0,col:'#ff5040',crit:true});if(P.hp<=0){G.lastBy='전멸 장판';die()}}
  if(W.t>=.95){if(W.n>1){W.n--;W.st='aim';W.t=0;const o=W.c;W.c=wp43Pick(o.x,o.y,65,140,b,2);W.T=2}else{wp43End()}}}}
function wp43Go(b,n){const a=Math.random()*6.283;WP={st:'go',t:0,n,art:wp43Art(b),bx0:b.x,by0:b.y,bx1:P.x+Math.cos(a)*50,by1:P.y-40+Math.sin(a)*12,E:[]};G.wp43=1;WARN.length=0;EB.length=0;if(typeof BB40!=='undefined')BB40.length=0;b.wpN=(b.wpN||0)+1;rlEv('전멸 장판 → '+b.d.name+' '+Math.round(b.hp/b.max*100)+'%')}
function wp43Boom(){const W=WP;W.E=[];const x0=P.x-VW/2,y0=P.y-VH/2;let n=0;for(let gy=0;gy<5;gy++)for(let gx=0;gx<5;gx++){if(n>=22)break;const x=x0+(gx+.5+rand(-.3,.3))*VW/5,y=y0+(gy+.6+rand(-.25,.25))*VH/5;if(Math.hypot((x-W.c.x)/(WR43+14),(y-W.c.y)/((WR43+14)*WAR43))<1)continue;W.E.push({x,y,d:Math.random()*.3});n++}
 W.E.sort((a,b)=>a.y-b.y);addShake(5,.5);snd('fire_burst',.8,200);G.flash=Math.max(G.flash||0,.25)}
function wp43End(){const b=G.boss;WP=null;G.wp43=0;if(b&&!b.dead){b.wpEnd=G.t;b.tgH=0;if(bo39(b)){b.op39T=G.t+2;b.op39Cd=G.t+10;b.tgH=2;b.hitT=.35;TX.push({x:b.x,y:b.y-b.h-8,v:'빈틈!',t:0,col:'#ffe08a',crit:true});PFQ.push({k:'st',t:0,life:2,L:[b]})}}}
function wp43Fr(L,i,x,y,w,a){const f=L[Math.max(0,Math.min(L.length-1,i|0))];if(!f||!WP43I.complete||!WP43I.naturalWidth)return;const k=w/f[2];lc.save();lc.globalAlpha=a==null?1:a;lc.drawImage(WP43I,f[0],f[1],f[2],f[3],RP(x-f[4]*k),RP(y-f[5]*k),RP(f[2]*k),RP(f[3]*k));lc.restore()}
/* 바닥 층: 어둡게 + 원만 밝게 (캐릭터는 이 위에 그려져 또렷함) */
function wp43Under(cx,cy){const W=WP;if(!W||!W.c||W.st==='go')return;const X=W.c.x-cx,Y=W.c.y-cy,ring=WP43.f.ring;
 lc.save();lc.fillStyle='rgba(0,0,0,.55)';lc.beginPath();lc.rect(0,0,VW,VH);lc.ellipse(X,Y,WR43,WR43*WAR43,0,0,6.283);lc.fill('evenodd');lc.restore();
 const i=Math.floor(G.t*8)%ring.length,f=ring[i];wp43Fr(ring,i,X,Y+WR43*WAR43,WR43*2,1)}
function wp43Top(cx,cy){const W=WP;if(!W||W.st!=='boom')return;const L=WP43.f[W.art];for(const e of W.E){const t=W.t-e.d;if(t<0)continue;const i=Math.floor(t/.7*6);if(i>5)continue;wp43Fr(L,i,e.x-cx,e.y-cy,48,1)}}
