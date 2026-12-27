var out='',ANS=['Yes','Partly','No','Not sure'],W={Yes:0,Partly:.5,No:1,'Not sure':1};
EX={get:function(){return null},set:function(){}};
var rows=all('.q1'),val=function(d){var c=d.querySelector('input:checked');return c?c.value:''};
draw=function(){var g=[],n=0,p=0,t=0,hi=0;rows.forEach(function(d,k){var v=val(d),q=QS[k];d.classList.toggle('gap',!!v&&v!=='Yes');if(!v)return;n++;t+=q[2];p+=q[2]*W[v];if(q[2]===3&&W[v]===1)hi++;if(v!=='Yes')g.push({q:q,v:v,s:q[2]*W[v],k:k,m:d.querySelector('textarea').value.trim()})});
 g.sort(function(a,b){return b.s-a.s||a.k-b.k});put('g3c-contract',{gaps:g.map(function(x){return x.q[0]}),n:n});
 head(!n?'Answer any question to start.':hi?'Pause before you sign. '+hi+(hi===1?' big gap':' big gaps')+' so far.':g.length?'No big gaps so far. '+g.length+(g.length===1?' smaller one':' smaller ones')+' to fix.':n===QS.length?'No gaps found. Still have your lawyer read it.':'No gaps so far.');
 $('t1').textContent=n+' of '+QS.length;$('t2').textContent=g.length;$('t3').textContent=t?Math.round((1-p/t)*100)+'%':'?';
 var o=$('ctL');o.textContent='';g.forEach(function(x){var l=el('li');l.appendChild(el('b','',x.q[0]));l.appendChild(el('span','',(x.v==='Partly'?'Partly there. ':x.v==='Not sure'?'Not sure yet. ':'Missing. ')+x.q[3]));o.appendChild(l)});
 if(!n){out='';return}
 var a=['CONTRACT CHECK: WHAT TO FIX BEFORE WE SIGN',txt('ctN','[name of the contract]'),'',n+' of '+QS.length+' questions answered. '+g.length+(g.length===1?' gap':' gaps')+' found, '+hi+' of them big.'];
 [['MOST IMPORTANT',3],['NEXT',2]].forEach(function(z){var h=g.filter(function(x){return x.q[2]===z[1]});if(h.length){a.push('',z[0]);h.forEach(function(x){a.push('- '+x.q[0]+'. We answered: '+x.v.toLowerCase()+'. '+x.q[3]+(x.m?' Our note: '+x.m:''))})}});
 var L=rows.map(function(d,k){return val(d)?'':QS[k][0]}).filter(Boolean);if(L.length&&L.length<QS.length)a.push('','NOT ANSWERED YET',L.map(function(x){return '- '+x}).join(NL));
 a.push('','Our lawyer should turn these into contract terms. This list is not legal advice.');out=a.join(NL)};
act('tkX',function(){return out},function(t){copy(t,$('ctL'))});act('tkZ',function(){return out},function(t){printText(t,'Contract check')});act('tkR',function(){return out},function(t){word(t,'contract-check')});start('See my list');
