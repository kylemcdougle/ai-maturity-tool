// turns normal JS into JS without "<" or "&", which WordPress rewrites inside HTML blocks
import * as babel from '@babel/core';import fs from 'fs';
const t=babel.types,src=fs.readFileSync(process.argv[2],'utf8');
const plug=()=>({visitor:{
 LogicalExpression:{exit(p){if(p.node.operator!=='&&')return;const{left:a,right:b}=p.node;p.replaceWith(t.conditionalExpression(a,b,t.isIdentifier(a)?t.cloneNode(a):t.unaryExpression('!',t.numericLiteral(1))))}},
 AssignmentExpression(p){if(p.node.operator.includes('&')||p.node.operator.includes('<'))throw p.buildCodeFrameError('operator')},
 BinaryExpression:{exit(p){const o=p.node.operator;if(o==='<'||o==='<='){p.node.operator=o==='<'?'>':'>=';[p.node.left,p.node.right]=[p.node.right,p.node.left]}else if(o.includes('&')||o==='<<')throw p.buildCodeFrameError('operator')}},
 StringLiteral(p){if(/[<&]/.test(p.node.value))p.node.extra={rawValue:p.node.value,raw:JSON.stringify(p.node.value).replace(/</g,'\\x3c').replace(/&/g,'\\x26')}},
 RegExpLiteral(p){if(/[<&]/.test(p.node.pattern))p.node.pattern=p.node.pattern.replace(/</g,'\\x3c').replace(/&/g,'\\x26')},
 TemplateElement(p){if(/[<&]/.test(p.node.value.raw))throw p.buildCodeFrameError('use a plain string here')}
}});
let out=babel.transformSync(src,{plugins:[plug],compact:true,comments:false,configFile:false,babelrc:false,parserOpts:{allowReturnOutsideFunction:true}}).code;
// WordPress turns ]]> into ]]&gt; when it shows a page, which breaks the script. a[b[0]]>1 makes that by accident.
out=out.replace(/\]\]>/g,']] >');
if(/[<&]/.test(out)){const i=out.search(/[<&]/);console.error('left over:',out.slice(Math.max(0,i-60),i+20));process.exit(1)}
new Function(out);fs.writeFileSync(process.argv[3],out);console.log('plain js',out.length);
