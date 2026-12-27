/* checklist maker */
var KEYS=Object.keys(T),MEM={},cur='fence',last='',PCSS=PCS;
var addRow=function(t,on){var d=el('div','it'),c=el('input'),a=el('textarea');c.type='checkbox';c.checked=on!==false;c.setAttribute('aria-label','Use this item');a.rows=2;a.value=t||'';a.setAttribute('aria-label','Checklist item');d.appendChild(c);d.appendChild(a);$('tkI').appendChild(d);return a};
var grab=function(){return all('.it').map(function(d){return [d.children[0].checked?1:0,d.children[1].value]})};
var load=function(k){cur=k;$('tkT').value=k;$('tkI').textContent='';var m=MEM[k];if(m){m.r.forEach(function(x){addRow(x[1],!!x[0])});$('tkH').value=m.h}else{T[k][1].forEach(function(x){addRow(x)});$('tkH').value=k==='blank'?'':T[k][0]}$('tkDg').checked=m?!!m.d:!!DIG[k];$('tkUn').hidden=!m};
EX={get:function(){return{k:cur,m:MEM}},set:function(x){if(x&&x.m){Object.keys(x.m).forEach(function(k){if(T[k])MEM[k]=x.m[k]});load(T[x.k]?x.k:'fence')}else load('fence')},wipe:function(){MEM={};load(cur)}};
draw=function(){var P=txt('tkP','[your city or county]'),H=txt('tkH','[checklist name]'),W=txt('tkW','[website, email or counter]').replace(/[.\s]+$/,''),C=txt('tkC','[phone or email]'),D=num('tkD'),F=txt('tkFe'),O=txt('tkOp'),L=grab().filter(function(x){return x[0]&&x[1].trim()}).map(function(x){return x[1].trim()});
 var dd=D?fix(D)+(D===1?' work day':' work days'):'[number] work days',o=$('tkO');o.textContent='';o.appendChild(el('h3','',H+' checklist'));o.appendChild(el('p','',P));o.appendChild(el('p','','Send all of these together. We can only start when we have the full set.'));
 var u=el('ul','bx');L.forEach(function(x){var i=el('li');i.appendChild(el('i'));i.appendChild(el('span','',x));u.appendChild(i)});o.appendChild(u);
 var S=['Send it here: '+W,'We check that nothing is missing within '+dd+'.','If something is missing, we tell you what it is.','If it is all there, we start the review.'],M=group('mis');
 var X=[];if(F)X.push(['What it costs',F]);if($('tkDg').checked)X.push(['Before you dig','Call 811 a few days before any digging. It is free. They mark the buried lines so you do not hit one.']);
 o.appendChild(el('h4','','What happens next'));var n=el('ol');S.forEach(function(x){n.appendChild(el('li','',x))});o.appendChild(n);
 X.forEach(function(x){o.appendChild(el('h4','',x[0]));o.appendChild(el('p','',x[1]))});
 if(M.length){o.appendChild(el('h4','','Why forms get sent back'));var m=el('ul');M.forEach(function(x){m.appendChild(el('li','',x+'.'))});o.appendChild(m)}
 o.appendChild(el('h4','','Stuck? Ask first'));o.appendChild(el('p','',C));if(O)o.appendChild(el('p','',O));
 last=[H.toUpperCase()+' CHECKLIST',P,'','Send all of these together. We can only start when we have the full set.',''].concat(L.map(function(x){return '[  ] '+x}),['','WHAT HAPPENS NEXT'],S.map(function(x,i){return (i+1)+'. '+x}));
 X.forEach(function(x){last.push('',x[0].toUpperCase(),x[1])});if(M.length)last=last.concat(['','WHY FORMS GET SENT BACK'],M.map(function(x){return '- '+x+'.'}));last=last.concat(['','STUCK? ASK FIRST',C],O?[O]:[]).join(NL);
 var v=level(L.join('. ')),pg=pages(last);head(L.length+' items'+(pg>1?'. It runs over one page.':'. Fits on one page.'));$('tkG').textContent='Rough reading level: '+(v>3?'grade '+v:'grade 3 or lower')+'.'+(L.length>12?' That is a long list. Can you cut one?':v>9?' Try shorter words.':'')};
var hold=function(){MEM[cur]={r:grab(),h:$('tkH').value,d:$('tkDg').checked?1:0};$('tkUn').hidden=false};
$('tkI').addEventListener('input',hold);$('tkI').addEventListener('change',hold);$('tkH').addEventListener('input',hold);$('tkDg').addEventListener('change',hold);
$('tkT').addEventListener('change',function(e){load($('tkT').value)});
$('tkA').addEventListener('click',function(){addRow('').focus();hold();draw()});
$('tkUn').addEventListener('click',function(){if(!confirm('Go back to our starting list for this one?'))return;delete MEM[cur];load(cur);keep();draw()});
act('tkX',function(){return last},function(t){copy(t,$('tkO'))});act('tkR',function(){return last},function(t){word(t,'permit-checklist')});act('tkZ',function(){return last},function(){paper($('tkO'),PCSS,'Checklist')});start('See my handout');
