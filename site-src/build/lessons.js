var out='',cur=0,TS=all('#tb button'),rows=all('.q1');
EX={get:function(){return cur},set:function(v){if(typeof v==='number'&&v>=0&&v<STG.length)cur=v},wipe:function(){cur=0}};
var val=function(d){var c=d.querySelector('input:checked');return c?c.value:''};
var show=function(){TS.forEach(function(b){b.setAttribute('aria-pressed',+b.dataset.k===cur)});rows.forEach(function(d){d.hidden=+d.dataset.g!==cur});var n=cur+1;$('lsN').textContent=n<STG.length?'Next stage: '+STG[n]:'Back to the first stage'};
var pick=function(k,go){cur=k;keep();draw();if(go){var f=rows.filter(function(d){return !d.hidden})[0];$('tb').scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});f.querySelector('input').focus({preventScroll:true})}};
draw=function(){show();var g=[],n=0;rows.forEach(function(d,k){var v=val(d);d.classList.toggle('gap',!!v&&v!=='Yes');if(!v)return;n++;if(v!=='Yes')g.push({q:QS[k],v:v})});
 head(!n?'Answer any question to start.':g.length?g.length+(g.length===1?' thing':' things')+' to fix, from '+n+(n===1?' answer.':' answers.'):'No gaps in '+n+(n===1?' answer.':' answers.')+(n===QS.length?' Go find one more. There is always one more.':''));
 var o=$('lsL');o.textContent='';g.forEach(function(x){var l=el('li');l.appendChild(el('b','',x.q[1]));l.appendChild(el('span','',x.q[2]+' '));if(x.q[4]){var a=el('a','',x.q[3]);a.href=x.q[4];l.appendChild(a)}o.appendChild(l)});
 if(!n){out='';return}
 var a=['PROJECT CHECKUP: WHAT TO FIX FIRST',txt('lsP','[name of the project]'),nice(new Date()),'',n+(n===1?' question':' questions')+' answered. '+g.length+(g.length===1?' gap':' gaps')+' found.'];
 STG.forEach(function(s,i){var h=g.filter(function(x){return x.q[0]===i});if(h.length){a.push('',s.toUpperCase());h.forEach(function(x){a.push('- '+x.q[1]+'. '+x.q[2]+(x.v==='Not sure'?' We are not sure yet, so find out first.':'')+' Who: ______________ By: __________')})}});
 a.push('','The questions come from nine official records of real projects: g3c.io/permit-system-lessons-learned');out=a.join(NL)};
TS.forEach(function(b){b.addEventListener('click',function(){pick(+b.dataset.k,false)})});
$('lsN').addEventListener('click',function(){pick(cur+1<STG.length?cur+1:0,true)});
act('tkX',function(){return out},function(t){copy(t,$('lsL'))});act('tkZ',function(){return out},function(t){printText(t,'Project checkup')});act('tkR',function(){return out},function(t){word(t,'project-checkup')});start('See my list');
