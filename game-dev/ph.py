import subprocess,json
class S:
    def __init__(s,t): s.t=t
    def rep(s,a,b,n=1):
        c=s.t.count(a);assert c==n,(c,a[:160]);s.t=s.t.replace(a,b)
    def ast(s):
        r=subprocess.run(['node','/home/claude/work/ast.js'],input=s.t.encode(),capture_output=True);d=json.loads(r.stdout);u=s.t.encode('utf-16-le')
        L=sorted({x for v in d['fn'].values() for x in v}|{y for q in d['iff'] for y in q[:2]}|{y for q in d['iff'] if q[2] for y in q[2]});M={};last=0;n=0
        for x in L:n+=len(u[2*last:2*x].decode('utf-16-le'));last=x;M[x]=n
        if d['err']:raise Exception(d['err'])
        s.F={k:[M[a],M[b]] for k,(a,b) in d['fn'].items()};s.I=[[M[a],M[b],[M[c[0]],M[c[1]]] if c else None] for a,b,c in d['iff']];return s
    def fn(s,name): s.ast();a,b=s.F[name];return s.t[a:b]
    def setfn(s,name,new): s.ast();a,b=s.F[name];s.t=s.t[:a]+new+s.t[b:]
    def infn(s,name,a,b,n=1):
        f=s.fn(name);assert f.count(a)==n,(name,f.count(a),a[:120]);s.setfn(name,f.replace(a,b))
def head(): return subprocess.check_output(['git','-C','/home/claude/kakebu','show','7077f62:game/index.html']).decode()
