import json,re,sys,os,shutil,html
sys.path.insert(0,'/home/claude/work');import dump
from PIL import Image
dump.AT.update({11:'anim13',12:'anim14',13:'anim15',14:'anim16',15:'anim17',16:'anim19',17:'anim20',18:'anim21',19:'anim22'})
D=json.load(open('codex/data.json'));o=open('codex/old.html').read();G='/home/claude/kakebu/game/assets/'
OUT='codex/out';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT+'/img')
E=lambda s:html.escape(str(s),quote=False)
old={m[1]:m for m in re.finditer(r'<h4>([^<]+?) <span.*?<p class="ds">(.*?)</p>',o,re.S)}
olds={m[1]:m[2] for m in re.finditer(r'<article class="sk" data-q="([^"]+)">.*?<span class="grp">([^<]*)</span>',o,re.S)}
lore={m[1]:m[2] for m in re.finditer(r'<article class="sk" data-q="([^"]+)">(?:(?!</article>).)*?<p class="lore">([^<]*)</p>',o,re.S)}
def pic(name,f):
    p=f'{OUT}/img/{name}.png'
    if not os.path.exists(p):
        im=dump.src(f);b=im.getbbox();im=im.crop(b);k=2 if max(im.size)<140 else 1;im.resize((im.width*k,im.height*k),0).save(p,optimize=True)
    return f'img/{name}.png'
Image.open(G+'icons.webp').save(OUT+'/img/icons.png',optimize=True)
KEEP=['knight']+[f'bwolf{i}' for i in range(1,6)]
# ---- skills
def sk(x):
    L=[re.sub(r'<[^>]+>','',q).lstrip('· ').strip() for q in x['d'].split('<br>')]
    ic=re.search(r'style="([^"]+)"',x['i']);ic=f'<i class="ico" style="{ic[1]}"></i>' if ic else f'<span style="font-size:28px">{x["i"]}</span>'
    n=x['n'];l=f'<p class="lore">{lore[n]}</p>' if n in lore else '';g=f'<span class="grp">{olds[n]}</span>' if n in olds and olds[n] else ''
    a,b=x['a'],x['b']
    mx='Lv3' if x['id']=='landslide' else 'Lv5'
    return f'<article class="sk" data-q="{n}"><header>{ic}<h4>{n}</h4>{g}</header>{l}<ul class="fx">'+''.join(f'<li>{E(q)}</li>' for q in L if q)+f'</ul><dl><dt>Lv1</dt><dd>{E(re.sub("<[^>]+>","",a))}</dd><dt>{mx}</dt><dd>{E(re.sub("<[^>]+>","",b))}</dd></dl></article>'
S=[x for x in D['SK'] if not x['off']];T=lambda t:[x for x in S if x['t']==t]
SKH=''.join(f'<h3>{h} <small class="ct">{len(T(t))}종</small></h3><div class="grid">'+''.join(map(sk,T(t)))+'</div>' for t,h in(('b','버튼 스킬'),('a','공격 스킬 (자동)'),('s','스탯')))
# ---- tree
BR=[('phy','검','기본 공격과 대시를 강하게')];brs=[]
for t in D['TREE']:
    if t['br'] not in brs:brs.append(t['br'])
print(brs);osum=re.findall(r'<summary><b>([^<]*)</b><span>([^<]*)</span></summary>',o);print(osum,len(D['TREE']))
N={t['id']:t['n'] for t in D['TREE']};X={}
for t in D['TREE']:
    if t.get('x'):X[t['x']]=X.get(t['x'],0)+1
def tn(t):
    r=' · '.join(f'{N[a]} {b}' for a,b in (t.get('req') or []) if a in N)
    return f'<li><div><b>{t["n"]}</b>'+(' <span class="star">★ 특수</span>' if t.get('sp') else '')+(' <span class="alt">갈림길</span>' if t.get('x') and X[t['x']]>1 else '')+f'<p>{E(re.sub("<[^>]+>","",t["d"]))}</p>'+(f'<small>필요: {r}</small>' if r else '')+f'</div><em>{t["max"]}단계</em></li>'
TRH=''.join(f'<details class="tb"{" open" if i==0 else ""}><summary><b>{osum[i][0]}</b><span>{osum[i][1]}</span></summary><ul>'+''.join(tn(t) for t in D['TREE'] if t['br']==b)+'</ul></details>' for i,b in enumerate(brs))
# ---- monsters
ED=D['ED'];MD=D['MDESC'];W={}
for m,L in D['WV'].items():
    for w in L:
        for k,_ in w:W.setdefault(k,[]);(m in W[k]) or W[k].append(m)
W.setdefault('rshield',['event'])
CW={'lcow':('사냥 중 가끔 나타나는 겁 많은 젖소. 도망 다니다가, 잡으면 소의 왕국으로 가는 붉은 포털이 열린다','길을 잃은 건 젖소일까, 너일까.'),'kcow':('떼로 몰려와 식칼로 내려친다','왕국의 백성은 모두 도축업에 종사한다.'),'bison':('멀리서 땅을 긁은 뒤 일직선으로 들이받는다','멈추는 법을 배운 적이 없다.'),'kbull':('정예. 거대한 망치로 땅을 내려친다. 주변의 젖소까지 말려든다','도살장에서 살아 나온 유일한 황소.')}
EX={'fsoldier':'3~5마리 무리로 다가와 벤다'}
def mo(k):
    d=ED[k];ar=W.get(k) or [];g=ar[:]
    if k in CW:g=['cow']
    elif k[0]=='m' and k[1].isupper():g=['min']
    elif not g:g=['event']
    if k in CW:ds,lo=CW[k]
    elif MD.get(k):ds,lo=MD[k][1],MD[k][2]
    else:ds=old[d['n']][2] if d['n'] in old else '';lo=''
    if d['h'] and d['n'] in old:ds=old[d['n']][2];lo=''
    tag='<span class="te">정예</span>' if d['el'] else '<span class="tn">일반</span>'
    if not ds:print('nodesc',k)
    return g[0],f'<article class="mo" data-m="{" ".join(g)}" data-q="{d["n"]}"><div class="pic"><img src="{pic(k,d["f"])}" alt="" loading="lazy"></div><div class="inf"><h4>{d["n"]} {tag}</h4><p class="st"><b>체력</b> {d["hp"]:,} <b>공격</b> {d["dm"]} <b>속도</b> {d["sp"]}</p><p class="ds">{ds}</p>'+(f'<p class="lo">{lo}</p>' if lo else '')+'</div></article>'
ORD=['prairie','grave','ice','cow','min','event'];M=[mo(k) for k,d in ED.items() if not d['b'] and not d['bt'] and k not in('swordm','hknight','lancer','leon','elis','balt','kail')];M.sort(key=lambda x:ORD.index(x[0]))
GN={'prairie':'고요한 초원','grave':'망자의 묘지','ice':'얼어붙은 성채','cow':'소의 왕국','min':'보스 졸개','event':'이벤트'}
CH=f'<button type="button" data-f="all" aria-pressed="true">전체 {len(M)}</button>'+''.join(f'<button type="button" data-f="{k}" aria-pressed="false">{v}</button>' for k,v in GN.items())
# ---- bosses
BO=[('bargul','고요한 초원 · 중간 보스 50%',''),('baal','고요한 초원 · 최종 보스 100%','뿔 → 불길 시간이 절반'),('gkeeper','망자의 묘지 · 중간 보스 50%',''),('fking','망자의 묘지 · 최종 보스 100%','왕관 → 소환하는 수가 절반, 소환 간격 9~11초가 12~16초로'),('fhero','얼어붙은 성채 · 중간 보스 50%',''),('lich','얼어붙은 성채 · 최종 보스 100%','얼음 왕관 → 얼음탄 5발이 3발로'),('kking','소의 왕국 · 숨은 보스','칼날 왕관 → 소 떼 돌진과 부하가 절반')]
KD=('소 떼를 부르고, 도끼로 땅을 내려친다. 체력 절반 아래로 떨어지면 더 거세진다','왕관 대신 식칼을 쓴 젖소들의 황제. 웃으면 죽는다.')
def bo(k,w,p):
    d=ED[k];ds,lo=(MD[k][1],MD[k][2]) if MD.get(k) else KD
    return f'<article class="bo"><img src="{pic(k,d["f"])}" alt="" loading="lazy"><div><p class="when">{w}</p><h4>{d["n"]}</h4><p class="st"><b>체력</b> {d["hp"]:,} <b>공격</b> {d["dm"]}</p><p class="ds">{ds}</p><p class="lo">{lo}</p>'+(f'<p class="pb"><b>부위 파괴</b> {p}</p>' if p else '')+'</div></article>'
BH=''.join(bo(*b) for b in BO)
bw={m[1]:m[2] for m in re.finditer(r'<h4>([^<]+)</h4><p class="st">[^§]*?</p><p class="ds">(.*?)</p>',o)}
def hv(k,ds,lo):return f'<article class="bo"><img src="{pic(k,ED[k]["f"])}" alt="" loading="lazy"><div><p class="when">용사 파티 · 진행도 60%부터</p><h4>{ED[k]["n"]}</h4><p class="st"><b>체력</b> 내 공격력에 맞춰짐</p><p class="ds">{ds}</p><p class="lo">{lo}</p></div></article>'
HVH=hv('leon','두 번 베기, 방패로 앞쪽 막기(피해 85% 감소), 돌진, 뛰어올라 내려찍는 심판. 내려찍은 뒤가 빈틈이에요. 마지막까지 남으면 도망치지 않아요.','그 검은… 설마… 단장님…?')+hv('elis','빛 화살과 치료. 처음 쓰러진 동료를 한 번 되살려요. 기도와 기적은 때려서 끊을 수 있어요.','부디 저 영혼에 안식을.')+hv('balt','불덩이 세 발, 가까이 가면 순간이동, 큰 유성 하나와 작은 유성 넷.','흥, 잔챙이들 사이에 볼만한 게 하나 있었군.')+hv('kail','조준선을 보여주고 쏘는 빠른 화살, 붙으면 뒤로 뛰기, 하늘에서 쏟아지는 화살비.','…사정거리 안이야.')
BT=''.join(f'<article class="bo w"><img src="{pic(k,ED[k]["f"])}" alt="" loading="lazy"><div><p class="when">현상수배 · {GN[m]}</p><h4>{ED[k]["n"]}</h4><p class="st"><b>체력</b> {ED[k]["hp"]:,}+ <b>공격</b> {ED[k]["dm"]}+</p><p class="ds">{bw.get(ED[k]["n"],"")}</p></div></article>' for m in('prairie','grave','ice') for k in D['BTYL'][m])
RW='골드 300 · 쇳조각 3개 · 왕의 핵 50% (첫 승리·두 번째 승리·무피해면 확정) · 첫 승리는 영구 크리티컬 확률 +1% · 세 번째 승리는 인정 도장과 뒷이야기'
def du(k,w,ds,g,lo):return f'<article class="bo"><img src="{pic(k,ED[k]["f"])}" alt="" loading="lazy"><div><p class="when">{w} · 35% · 한 판에 한 번</p><h4>{ED[k]["n"]}</h4><p class="st"><b>체력</b> 내 공격력에 맞춰짐 · 이길 때마다 +10% (최대 3번)</p><p class="ds">{ds}</p><p class="pb"><b>이길수록</b> {g}</p><p class="lo">{lo}</p><p class="pb"><b>승리 보상</b> {RW}</p></div></article>'
DUH=du('swordm','고요한 초원','내려베기, 삼연참, 발도, 날아가는 검기 두 번. 체력이 절반이 되면 화면을 가르는 월하일섬. 피하면 1.6초 빈틈, 피해 1.5배.','1승: 반격 자세(붉은 원 안에서 스킬을 쓰거나 다가가면 되받아침) · 2승: 왕복 발도, 월하일섬 두 번 · 3승: 두 줄로 교차하는 진검승부','그는 아직도 마지막 상대를 찾고 있다.')+du('hknight','망자의 묘지','느리고 무거워요. 크게 휩쓸기, 뛰어올라 내려찍기, 자기 머리 던지기. 체력이 절반이 되면 세 번 연달아 내려찍는 처형. 끝나고 칼이 박히면 피해 1.5배.','1승: 던진 머리가 나를 쫓아옴 · 2승: 휩쓸기를 왕복으로, 처형 두 번 · 3승: 처형이 다섯 번 연달아','머리는 늘 그의 곁에 떠 있다. 대검을 두 손으로 쥐어야 하니까.')+du('lancer','얼어붙은 성채','거리를 벌리고 빠르게 세 번 찌르기, 창 던지기. 던진 창을 되찾기 전까지는 맨손이라 빈틈이에요. 체력이 절반이 되면 땅이 얼어붙고, 하얀 원 안만 안전해요.','1승: 찌르기 네 번, 창을 뽑을 때 얼음이 솟음 · 2승: 얼음 의식을 두 번 연달아 · 3승: 안전한 원이 작아짐','창끝보다 가까이 온 자는 아직 없다.')
# ---- allies: keep the old block, refresh pictures, add pets
a0=o.index('<section class="band" id="ally">');a1=o.index('</section>',a0)+10;AL=o[a0:a1]
for k,f in D['C'].items():
    if f and f'img/{k}.png' in AL:pic(k,f)
for m in set(re.findall(r'img/(\w+)\.png',AL)):
    if not os.path.exists(f'{OUT}/img/{m}.png'):print('ally img missing',m)
pic('pika',D['pika']);pic('pikaS',D['pikaS'])
t=Image.open(G+'togepi.webp').convert('RGBA');cw=t.width/12;s=t.width/ (12*69);print('togepi',t.size,s)
c=t.crop((0,0,int(69*s),int(60*s)));c=c.crop(c.getbbox());c.resize((c.width*(2 if c.width<100 else 1),c.height*(2 if c.width<100 else 1)),0).save(OUT+'/img/togepi.png')
wk=''.join(f'<li><b>Lv{l}</b> {E(v["A"][0])} ({E(v["A"][1])}) <i>또는</i> {E(v["B"][0])} ({E(v["B"][1])})</li>' for l,v in D['wk'].items())
PET=f'''<h3 class="ah3">펫</h3><p>한 번 만나 데려오면, 사냥할 때마다 한 마리가 함께해요. 모습(기본·해골 모자)은 사냥마다 랜덤이에요.</p><div class="rules" style="margin-top:12px"><div><img class="pt" src="img/pika.png" alt=""><img class="pt" src="img/pikaS.png" alt=""><b>⚡ 피카츄</b><p>1.5초마다 가까운 적에게 정전기 45%. 적이 5마리 이상 모이면 100만 볼트를 시도하고, 성공하면 번개 두 줄기가 적 사이를 5번씩 튀며 0.6초 기절시켜요. 전기 구슬을 모을수록 성공 확률이 올라요. 레벨은 없어요.</p></div><div><img class="pt" src="img/togepi.png" alt=""><b>🥚 토게피</b><p>금화를 조금 더 얻고, 적의 공격이 가끔 빗나가요. 60초마다 손가락을 흔드는데 무엇이 나올지는 토게피도 몰라요.</p></div><div><b>🐺 그림자 늑대</b><p>묘지에서 구해 주면 따라와요. 함께 싸울수록 Lv5까지 자라고, 레벨마다 둘 중 하나를 골라요.</p><ul class="wk">{wk}</ul></div></div>'''
AL=AL.replace('<h2>동료</h2>','<h2>동료 · 펫</h2>'+PET,1)
# ---- armor kept, forge
r0=o.index('<section class="band" id="armor">');AR=o[r0:o.index('</section>',r0)+10]
FO=''.join(f'<li><div><b>{i} {n}</b><p>{(l+" (최대)") if l else ("사냥을 시작할 때 물약을 들고 감" if not u else f"단계마다 +{u}%")}</p></div><em>{m}단계</em></li>' for i,n,m,u,l in D['FORGE'])
WP=''.join(f'<li><b>{a}</b> 성공 {int(c*100)}% · 검은 쇳조각 {x}개'+(f' · 왕의 핵 {y}개' if y else '')+f' · 골드 단계×300</li>' for a,(n,c,x,y,g) in zip(('1~3단계','4~6단계','7~9단계','10단계'),D['W']))
FG=f'''<section class="band" id="forge"><div class="in"><h2>대장간</h2><p class="lead">사냥에서 모은 골드와 재료로 영구 강화해요. 검은 쇳조각은 정예(30%)·중간 보스·부서진 보스 부위에서, 왕의 핵은 최종 보스(반드시)·중간 보스(25%)·젖소의 황제에게서 나와요.</p><div class="rules" style="margin:0 0 18px"><div><b>⚔️ 검 벼리기 (최대 10단계)</b><p>단계마다 공격력 +2%. 실패할 때마다 다음 성공 확률이 10% 올라요.</p><ul class="wk">{WP}</ul></div></div><details class="tb" open><summary><b>골드 강화</b><span>되돌리면 쓴 골드의 70%를 돌려받음</span></summary><ul>{FO}</ul></details></div></section>'''
# ---- flow
TL=[('시작','맨몸 해골','근처의 갑옷을 지키는 몬스터를 잡으면 갑옷을 되찾아요. 여기서부터가 진짜 시작'),('20%','순찰대','이후 70~100초마다 무리 하나가 나를 찾아 순찰을 나와요 · 공격 스킬 Lv3까지 열림'),('25%','대습격 1','10초 전에 알려줘요. 초원은 한쪽에서 우르르, 묘지는 사방의 땅에서, 성채는 줄지어 행진 (48% · 75% · 90%에 한 번씩 더)'),('33%','모닥불','33~48% 사이 체력이 절반 이하면 피어나요 (83~98%에 한 번 더). 로브의 남자가 거래를 걸어와요'),('50%','중간 보스','초원 바르굴 · 묘지 묘지기 · 성채 몰락한 영웅'),('60%','밤','그림자 기사가 나타나고, 네 판에 한 번쯤 붉은 달이 떠요'),('100%','최종 보스','초원 바알로크 · 묘지 망자의 왕 · 성채 서리왕 리치. <b class="k">잡으면 이번 사냥은 끝</b>')]
RL=[('🗺️ 진행도','시간이 아니라 처치로 차요. 지역이 바뀌어도 그대로 이어지고, 50%와 100%에는 그때 있는 지역의 보스가 나와요.'),('🎲 시작 지역','사냥마다 무작위. 바로 전과 같은 지역에서는 시작하지 않아요. 맨 처음 하는 사람은 초원부터.'),('⚖️ 지역의 성격','몬스터 수와 난이도는 비슷하고 구성이 달라요. 초원은 달려드는 적, 묘지는 방패와 궁수로 버티는 적, 성채는 줄지어 오거나 뒤를 노리는 적.'),('🌀 차원의 균열','지역마다 한 번 반드시 열려요. 어디로 가는지는 들어가 봐야 알아요. 균열로 옮길 땐 몬스터가 세지지 않아요.'),('🏁 끝','최종 보스를 잡으면 그 자리에서 한 판이 끝나요. 한 판은 15분쯤이에요.'),('👑 주력','한 계열의 스킬을 먼저 3개 모으면 그 길이 주력이 돼요. 그 뒤로 다른 계열의 새 스킬은 2개까지. 가진 스킬은 계속 올릴 수 있어요. 데스나이트 모습도 길을 따라가요: 파괴는 붉은 불꽃과 불씨 흐르는 검, 지배는 하얀 불꽃과 뾰족한 검은 검, 저주는 보라 불꽃과 지네뼈 칼.'),('🔥⛓️💀 세 계열','파괴 (플레임 슬래시 · 사신의 돌격 · 천벌의 낙뢰 · 시체 폭발 · 버그베어): 2개 스킬 피해 +10%, 4개 스킬 치명타. 지배 (데스 풀 · 포효 · 저주받은 창 · 심연의 손 · 혹한의 질주): 2개 멈추거나 느려진 적에게 +25%, 4개 데스 풀 내던지기·포효 영혼 삼키기 +50%. 저주 (사신의 표식 · 망자의 길 · 죽은 자의 숨결 · 뼈가시 갑옷 · 영혼 포식 · 죽음의 안개 · 원혼의 아가리): 2개 저주 시간 2배, 4개 폭발 범위 1.25배.'),('💀 저주','한 칸마다 받는 피해 +12%, 주는 피해 -14%. 3칸이 차면 터지고 옆의 적에게 1칸 번져요. 터진 적은 3.5초 동안 다시 걸리지 않아요. 적 머리 위 작은 해골이 저주예요.'),('🏹 사냥','찾아가서 잡는 적이 7, 몰려오는 적이 3이에요 (대습격과 이벤트는 빼고). 싸우는 소리를 들으면 가까운 무리가 깨어나요. 먼저 덮치면 첫 타가 2배, 우두머리를 잡으면 나머지가 2초 겁먹어요.'),('🎴 레벨업 카드','레벨마다 스킬 1장과 능력치 1장을 같은 화면에서 골라요. Lv4~5 카드는 2포인트. 레벨이 오르면 체력 50% 회복. 필요 경험치는 21 · 76 · 105 …'),('🔒 스킬 상한','공격 스킬은 처음엔 Lv2까지. 진행도 20% · 45% · 70%에 한 단계씩 열려요. 버튼 스킬은 늘 한 단계 위.'),('🔄 다시 뽑기','50골드부터 시작해 쓸 때마다 50골드씩 올라요. 재선택권을 사 가면 2회 무료.'),('💀 데스나이트','Lv4에 해금. 적을 잡아 죽음 게이지를 채우면 변신해요. 한 번 더 누르는 스킬은 사신의 돌격, 데스 풀, 플레임 슬래시뿐이고 나머지는 저절로 이어져요.'),('🦴 자동으로 배우는 것','Lv2 뼈 벽, Lv10 산사태. 산사태는 대지의 핵을 주워서 Lv3까지 키워요 (보스 1개 · 정예 10% · 맹장 승리 1개).'),('💥 크리티컬','기본 2% + 스킬 트리 최대 5% + 현상수배 1명당 0.5% + 보스 첫 처치 1명당 0.5% + 맹장 첫 승리 1명당 1%. 최대 25%.'),('👑 보스 첫 처치','한 명마다 최대 체력 +2%, 크리티컬 확률 +0.5%가 영구히 붙어요 (6명).'),('🌑 전설 스킬','야영지를 소탕하면 드물게 나오는 고대 비전서로 배우는 한 방 스킬. 종말의 낫과 영원의 겨울(리치를 처음 잡으면 해금).'),('🛡️ 갑옷','맨몸일 때는 기본 공격 ×0.7, 스킬 ×0.8, 받는 피해 ×1.35.')]
FL='<section class="band" id="flow"><div class="in"><h2>한 판의 흐름</h2><p class="lead">적을 잡을수록 진행도가 차고, 50%와 100%에 보스가 나와요. 첫 최종 보스를 잡으면 한 판이 끝나요.</p>\n<ol class="tl">'+''.join(f'<li><time>{a}</time><b>{b}</b><span>{c}</span></li>' for a,b,c in TL)+'</ol><div class="rules">'+''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in RL)+'</div></div></section>'
# ---- events
EV=[('📜 돌발 의뢰','30초 처치 · 정예 사냥 · 20초 생존 · 도둑 추격 · 제단 수호 · 연계 중 하나. 성공하면 보상을 골라요.'),('🌕 붉은 달','밤이 되면 25% 확률로 90초 동안. 잡몹 이동 속도 ×1.2, 공격력 ×1.1. 정예는 능력은 그대로고 두 배 자주 나와요. 골드와 경험치 2배.'),('🐄 소의 왕국','15% 확률로 나타나는 길 잃은 젖소를 잡으면 포털이 열려요. 60초 동안 소 떼를 버티면 젖소의 황제 등장. 500골드, 쇳조각 3개, 왕의 핵, 황제의 방울. 져도 죽지 않고 쫓겨나요.'),('⚔️ 싸움 현장','농부와 쥐, 탈영병과 고블린처럼 서로 싸우는 무리를 만나요. 끼어들지 말지는 자유.'),('💰 현상수배','아주 드물게 이름 있는 정예가 나타나요.'),('🗡️ 맹장과의 일기토','세 판에 한 번쯤, 지역마다 한 명씩 있는 맹장이 기다리고 있어요. 곁에 잠깐 머물면 1대1. 다른 몬스터는 물러나 구경해요. 져도 체력 20%로 사냥은 계속돼요. 이길 때마다 더 강해져서 돌아와요 (3번까지).'),('🛡️ 용사 파티','진행도 60%부터 한 판에 한 번(절반의 확률, 처음은 반드시). 빛기둥이 떨어져 주위 몬스터가 일격에 전멸하고, 데스나이트로 일어난 나와 네 용사가 싸워요. 싸우는 동안 대습격과 보스는 기다리고 변신 시간은 줄지 않아요. 보상은 물약 10, 대지의 핵 1(또는 스킬 +1), 그 판 변신 시간 +15%.'),('🧍 모험가','여행하는 모험가의 친구를 구하면 동료를 부르는 뿔피리를 받아요.'),('👾 균열 침입자','다른 세계의 전사들이 균열을 찢고 나와요. 진행이 깊을수록 센 조합.'),('🧬 길 잃은 무리','다른 지역 몬스터가 쏟아지고, 균열 감시자나 추적자가 따라와요.'),('🪙 황금 고블린','도망 다니며 금화를 흘려요.'),('⚙️ 강철 방패 행군','정면은 단단해요. 옆과 뒤를 노려요.'),('🦌 서리 순록 떼 · 빙하 섭취자','성채에서만. 달려오는 떼와 발밑에서 솟는 입.'),('🦶 뼈의 거인','묘지에서만. 내려찍는 발을 부수면 보물.'),('⚡ 신의 시험','아주 드물게 천둥의 신이 내려와요.'),('🔥 탐험','지역 곳곳에 보스 제단(미리 부르기), 고대 성소(돌기둥 · 빨강 공격력, 파랑 이동 속도, 금색 치명타 · 60초), 몬스터 야영지가 숨어 있어요.')]
QW=''.join(f'<li>{i} <b>{E(n)}</b>'+(f' · {E(d)}' if d and n!=d else '')+'</li>' for i,n,d in D['QRW'])
EVH='<section class="band" id="event"><div class="in"><h2>이벤트</h2><p class="lead">진행도에 맞춰 확률로 나와요. 대습격과 보스 앞뒤에는 나오지 않아요.</p><div class="rules" style="margin-top:0">'+''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in EV)+f'</div><h3 class="ah3">의뢰 보상 (하나 선택)</h3><ul class="wk big">{QW}</ul><p class="lead">정예 의뢰는 쇳조각 1개, 도둑 의뢰는 100골드가 덤으로 붙어요.</p></div></section>'
# ---- next
NXH='<section class="band" id="next"><div class="in"><h2>다음 후보 <span class="soon">아직 게임에 없음</span></h2><p class="lead">이야기만 나온 것이에요. 아직 정해지지 않았어요.</p><ul class="wk big"><li><b>🔥 새 지역 지옥문</b> · 구성은 초안. 최종 보스는 아직 안 정함</li><li><b>🛡️ 용사 파티 새 멤버</b> · 조합이 매번 달라지게</li><li><b>❄️ 성채 몬스터 추가</b> · 종류가 가장 적음</li><li><b>🗡️ 맹장 추가</b> · 쌍낫의 과부, 눈먼 궁수</li><li><b>🐉 불·얼음 드래곤, 갑옷 갈아입기</b> · 보류</li></ul></div></section>'
# ---- patch
P=D['PATCH'];pl=lambda L:'<ul class="pl">'+''.join(f'<li><b>{p["v"]}</b><ul>'+''.join(f'<li>{E(re.sub("<[^>]+>"," ",i))}</li>' for i in p['items'])+'</ul></li>' for p in L)+'</ul>'
PH=f'<section class="band" id="patch"><div class="in"><h2>패치노트</h2><p class="lead">게임에서는 메인 화면의 새 소식, 설정의 패치노트 버튼으로도 볼 수 있어요.</p>{pl(P[:8])}<details class="more"><summary>이전 패치노트 {len(P)-8}개</summary>{pl(P[8:])}</details></div></section>'
# ---- assemble
s=o
def swap(id,new):
    global s
    i=s.index(f'<section class="band" id="{id}">');j=s.index('</section>',i)+10;s=s[:i]+new+s[j:]
def inner(id,a,b,new):
    global s
    i=s.index(f'<section class="band" id="{id}">');x=s.index(a,i)+len(a);y=s.index(b,x);s=s[:x]+new+s[y:]
swap('flow',FL+'\n'+EVH);inner('skill','aria-label="스킬 검색"></div>','</div></section>',SKH)
i=s.index('<section class="band" id="tree">');x=s.index('<details',i);y=s.index('</section>',i);s=s[:x]+TRH+'</div>'+s[y:]
inner('mon','aria-label="지역">','</div>',CH);inner('mon','id="ml">','<p class="empty"',''.join(m[1] for m in M)+'</div>')
swap('boss',f'<section class="band" id="boss"><div class="in"><h2>보스 · 현상수배</h2><p class="lead">최종 보스와 젖소의 황제는 큰 기술을 쓸 때 뿔이나 왕관이 빛나요. 그때 두세 번 몰아쳐서 부수면 그 기술이 약해지고 검은 쇳조각 3개가 떨어져요. 보스와 맹장은 닿기만 해서는 다치지 않아요. 보스의 근접 공격은 붉은 원이 미리 알려 주니 그 밖으로 나가면 돼요.</p><div class="bg">{BH}</div><h3 class="bh3">맹장</h3><p class="lead">정예와 중간 보스 사이의 강자. 혼자서만 맞설 수 있어요.</p><div class="bg">{DUH}</div><h3 class="bh3">용사 파티</h3><p class="lead">네 명이 함께 나를 토벌하러 와요. 내가 보스가 되는 싸움이에요.</p><div class="bg">{HVH}</div><h3 class="bh3">현상수배</h3><p class="lead">처음 잡을 때마다 영구 크리티컬 확률 +0.5% (6명 모두 +3%).</p><div class="bg">{BT}</div></div></section>')
swap('ally',AL);swap('armor',AR+'\n'+FG);swap('patch',NXH+'\n'+PH)
s=s.replace('/900% 400% no-repeat','/900% 700% no-repeat').replace('ETERNAL SURVIVOR<br>일람표','The DEATH KNIGHT<br>일람표')
s=re.sub(r'망자의 안식처에서 깨어난 해골기사의 사냥 기록\.[^<]*',f'망자의 안식처에서 깨어난 해골기사의 사냥 기록. 스킬 {len(S)}종, 몬스터 {len(M)}종, 보스 {len(BO)}명, 이벤트와 동료, 패치노트까지 지금 버전 그대로 정리했어요.',s,1)
s=s.replace('v10.4 기준',D['ver']+' 기준',1)
s=re.sub(r'(<nav class="scroll">).*?(</nav>)',r'\1'+''.join(f'<a href="#{a}">{b}</a>' for a,b in [('flow','한 판의 흐름'),('event','이벤트'),('skill','스킬'),('tree','영구 스킬'),('mon','몬스터'),('boss','보스'),('ally','동료·펫'),('armor','갑옷'),('forge','대장간'),('next','다음 후보'),('patch','패치노트')])+r'\2',s,1,re.S)
s=s.replace("c.dataset.m===f","c.dataset.m.split(' ').includes(f)")
s=s.replace('left:62px;top:6px','left:74px;top:6px').replace('grid-template-columns:52px minmax(0,1fr);gap:4px 26px','grid-template-columns:64px minmax(0,1fr);gap:4px 26px').replace('left:57px;top:18px','left:69px;top:18px')
CSS='''<style>
.ct{font:14px "Noto Sans KR",sans-serif;color:var(--dim)}.lo{margin:4px 0 0;font-size:13px;font-style:italic;color:#a99c8c}.pb{margin:8px 0 0;font-size:14px;color:var(--ink)}.pb b{color:var(--ember);margin-right:6px}
.wk{margin:8px 0 0;padding-left:18px;color:var(--dim);font-size:14px}.wk.big{font-size:16px;max-width:80ch}.wk b,.tl .k{color:var(--ink);font:inherit;font-weight:700;display:inline}.wk li{margin:4px 0}
.pt{height:64px;margin-right:10px}.soon{font:14px "Noto Sans KR",sans-serif;color:#1a1420;background:var(--gold);border-radius:999px;padding:3px 12px;vertical-align:middle}.ah3{font-size:26px;color:var(--soul);margin:28px 0 8px}
#event,#forge{background:#18131d}
.rules b{display:block}.rules .wk b{display:inline;font:inherit;font-weight:700;color:var(--ink)}
</style>
</head><body>'''
s=s.replace('</head><body>',CSS,1)
open(OUT+'/index.html','w').write(s)
used=set(re.findall(r'img/(\w+)\.png',s));have={f[:-4] for f in os.listdir(OUT+'/img')};print('need from old',used-have,'unused',have-used,len(s),len(have),sum(os.path.getsize(OUT+'/img/'+f) for f in os.listdir(OUT+'/img')))
