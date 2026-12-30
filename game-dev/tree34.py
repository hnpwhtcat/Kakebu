from ptestN import *
async def main():
    async with async_playwright() as p:
        pg=await boot(p)
        print(await pg.evaluate("""()=>{const D=['spull','execB','ctr','msteal','thrift','legion','rbd','chgs','mdur','sluck','ally','tenac'];const T=typeof TREE!=='undefined'?TREE:typeof SKT!=='undefined'?SKT:null;if(!T)return 'no tree';const L=Array.isArray(T)?T:Object.values(T).flat();const ids=new Set(L.map(x=>x.id));const bad=L.filter(x=>[].concat(x.req||x.rq||x.pre||[]).some(r=>{const k=Array.isArray(r)?r[0]:r;return typeof k==='string'&&!ids.has(k)})).map(x=>x.id);return JSON.stringify({n:L.length,left:D.filter(d=>ids.has(d)),bad,keys:Object.keys(L[0])})}"""))
        await pg.evaluate("()=>{const k=Object.keys(localStorage);window.__k=k;for(const q of k){try{const o=JSON.parse(localStorage[q]);if(o&&o.sk){o.sk={bbr:1,ctr:3,legion:2,tenac:4,spull:1};o.sp=5;localStorage[q]=JSON.stringify(o);window.save=()=>{};window.__hit=q}}catch(e){}}}")
        print('저장키',await pg.evaluate("()=>window.__hit||window.__k.join()"))
        await pg.reload();await pg.wait_for_timeout(5000)
        print('환급 뒤',await pg.evaluate("()=>JSON.stringify([SAVE.sk,SAVE.sp,SAVE.treeRefund])"),pg.er[:2])
asyncio.run(main())
