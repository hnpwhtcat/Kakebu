# 다음 버전에서 바꿀 내용. build.py 가 저장소의 마지막 게임에 이걸 적용해 테스트판을 만든다.
# R(전,후,개수)=글자 바꾸기(개수가 다르면 멈춤) · I(함수,전,후)=그 함수 안에서만 · s.setfn(함수,새 코드)=함수 통째로
# 올린 뒤에는 run 안을 비운다. v12.38.3 판은 'v12.38.3: each curse skill'. v12.38.2 판은 'v12.38.2: pet haste'. v12.38.1 판은 'v12.38.1: control skills'. v12.38 판은 'v12.38: frost burst'. c38/v38.js, art38/ 도 그때 게임에 들어감.
def run(s):
    R=s.rep;I=s.infn
    # v12.38.4 (HAN 01-01 17:13 서리 폭발 더 은은하게, 17:15 데스나이트 산사태가 너무 어두움, 17:16 "올리자!"). 그림만, 피해·범위·타이밍 그대로
    # 1. 서리 폭발·화염 폭발: 진하기 절반, 마지막 안개 칸 빼서 짧게 (6칸 → 4칸, .55 → .4초), 화면 흔들림 없음
    R("FRB.push({x,y,t0:G.t,R,ice});snd(ice?'fire_burst':'ice_crack',.32);addShake(2,.12);","FRB.push({x,y,t0:G.t,R,ice});snd(ice?'fire_burst':'ice_crack',.32);")
    R("FRB=FRB.filter(b=>G.t-b.t0<.55);for(const b of FRB){const k=(G.t-b.t0)/.55,al=k>.75?(1-k)*4:1;","FRB=FRB.filter(b=>G.t-b.t0<.4);for(const b of FRB){const k=(G.t-b.t0)/.4,al=.5*(k>.75?(1-k)*4:1);")
    R("const j=Math.min(L.length-1,Math.floor(k*L.length));klD('fxSW',j,","const j=Math.min(3,Math.floor(k*4));klD('fxSW',j,")
    R("const F=IB38.f,q=F[Math.min(F.length-1,Math.floor(k*F.length))],","const F=IB38.f,q=F[Math.min(3,Math.floor(k*4))],")
    # 2. 데스나이트 산사태: 어두운 그림 대신 밝은 기본 그림을 1.25배로, 터질 때 가운데 한 번 더 번쩍, 흔들림 조금 더
    R("n:(dk?'em':'er')+zz,","n:'er'+zz,")
    R("ECH.push({n:r.n,i:r.i,x:r.x,y:r.y,f:r.f,t:-r.kk*H,end:.85+r.kk*.3,s:1,dk});if(Math.random()<.45)FX.push({k:'kl',g:'fxEB'+(dk?1:0),","ECH.push({n:r.n,i:r.i,x:r.x,y:r.y,f:r.f,t:-r.kk*H,end:.85+r.kk*.3,s:dk?1.25:1,dk});if(Math.random()<.45)FX.push({k:'kl',g:'fxEB0',")
    R("crkFX(P.x+c*5,P.y+9,P.x+c*L,P.y+9+sn*L*.75,dk?1:0,2.1,1);","crkFX(P.x+c*5,P.y+9,P.x+c*L,P.y+9+sn*L*.75,0,2.1,1);if(dk)FX.push({k:'kl',g:'fxFS',x:P.x+c*L*.55,y:P.y+4+sn*L*.55*.75,s:1.3,t:-H*.55,life:.45,cf:1,a:1});")
    R("addShake(5,.45);G.flash=Math.max(G.flash,.08);sfx('boom');P.s4cd=lsCd()*P.bcdm;","addShake(dk?6.5:5,.45);G.flash=Math.max(G.flash,dk?.14:.08);sfx('boom');P.s4cd=lsCd()*P.bcdm;")
    R("ECH.push({n:i>=n-1&&C.l?'elc':'elb',i:Math.random()*4|0,x:x+rand(-3,3),y:y+1,f:Math.random()<.5?-1:1,t:-t-.01,end:.62,s:1,dk:1})","ECH.push({n:i>=n-1&&C.l?'erc':'erb',i:Math.random()*4|0,x:x+rand(-3,3),y:y+1,f:Math.random()<.5?-1:1,t:-t-.01,end:.62,s:1.25,dk:1})")
    R("crkFX(P.x-C.c*6,P.y+10,P.x+C.c*26,P.y+10+C.sn*20,1,1,1);","crkFX(P.x-C.c*6,P.y+10,P.x+C.c*26,P.y+10+C.sn*20,0,1,1);")
    R("lc.rect(X-q[2]/2-2,Y-B-4,q[2]+4,H+6);lc.clip();lc.translate(X,Y+off);lc.scale(e.f,1);lc.drawImage(ASSET.anim18,q[0],q[1],q[2],q[3],-q[4]/2,-B,q[2]/2,H);lc.restore()}",
      "const z=e.s||1;lc.rect(X-q[2]/2*z-2,Y-B*z-4,q[2]*z+4,H*z+6);lc.clip();lc.translate(X,Y+off*z);lc.scale(e.f*z,z);lc.drawImage(ASSET.anim18,q[0],q[1],q[2],q[3],-q[4]/2,-B,q[2]/2,H);lc.restore()}")
    R("const VER='v12.38.3';","const VER='v12.38.4';")
    R(' {v:"v12.38.3",items:[',' {v:"v12.38.4",items:["❄️ 서리 폭발·화염 폭발 이펙트를 은은하게: 절반 진하기 · 더 짧게 · 화면 흔들림 없음 (얼고 깨지는 모습은 그대로)", "🪨 데스나이트 산사태: 어두운 그림 대신 밝은 기본 그림을 1.25배로 · 터질 때 한 번 더 번쩍 · 흔들림 조금 더 (맞는 범위는 그대로)"]},\n {v:"v12.38.3",items:[')
