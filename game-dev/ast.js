const fs=require('fs'),A=require('acorn'),W=require('acorn-walk');const h=fs.readFileSync(0,'utf8');const out={fn:{},iff:[],err:null};
const re=/<script[^>]*>([\s\S]*?)<\/script>/g;let m;while(m=re.exec(h)){if(m[1].length<50000)continue;const b=m.index+m[0].indexOf('>')+1;let ast;try{ast=A.parse(m[1],{ecmaVersion:2023,allowReturnOutsideFunction:true})}catch(e){out.err=e.message+' '+m[1].slice(Math.max(0,e.pos-120),e.pos+80);continue}
W.simple(ast,{FunctionDeclaration(n){if(!(n.id.name in out.fn))out.fn[n.id.name]=[b+n.start,b+n.end]},IfStatement(n){const s=m[1].slice(n.test.start,n.test.end);if(/^false\b/.test(s))out.iff.push([b+n.start,b+n.end,n.alternate?[b+n.alternate.start,b+n.alternate.end]:null])}})}
console.log(JSON.stringify(out));
