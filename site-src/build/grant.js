var out='';
EX={get:function(){return null},set:function(){}};
var bul=function(a){return a.map(function(x){return '- '+x+'.'}).join(NL)},ROW=[];
/* the full list and the program notes sit lower on the page, so read them from there */
var read_=function(){ROW=Array.prototype.map.call(document.querySelectorAll('#gaAll tbody tr[data-c]'),function(t){var c=t.cells,n=function(i){return +c[i].textContent.replace(/[^0-9]/g,'')};return{g:c[0].textContent,n:n(1),a:n(2),y:c[3].textContent}})};
var near=function(n){return ROW.map(function(r){return{r:r,d:Math.abs(Math.log(r.n/n))}}).sort(function(a,b){return a.d-b.d||a.r.a-b.r.a}).slice(0,8).map(function(x){return x.r})};
var mid=function(a){var b=a.slice().sort(function(x,y){return x-y}),k=b.length>>1;return b.length%2?b[k]:(b[k-1]+b[k])/2};
var span=function(a,b){return a===b?'Month '+a:'Months '+a+(b===a+1?' and ':' to ')+b};
var money=function(n){return n>=100?cash(Math.round(n)):cash(n)};
var last='';
draw=function(){
 var P=txt('gaP','[your place]'),S=$('gaS').value,N=num('gaN'),Q=num('gaQ'),D=num('gaD'),T=num('gaG'),O=num('gaO'),Y=num('gaY'),M=Math.round(num('gaM')),W=$('gaW').value,X=txt('gaX'),U=txt('gaU');
 var why=group('why'),part=group('part'),near8=N>0?near(N):[],am=near8.map(function(r){return r.a}).sort(function(a,b){return a-b}),m=am.length?mid(am):0;
 var st=S&&$('gaS').options[$('gaS').selectedIndex].text,abbr=S&&S!=='DC'?', '+S:'';
 head(!N?'Type how many people live there.':!O?'The middle grant for places your size was '+money(m)+'.':O>am[am.length-1]?money(O)+' is more than places your size got. Say why.':O<am[0]?money(O)+' is less than places your size got. Did you leave something out?':money(O)+' fits what places your size got.');
 var nb=$('gaNr');nb.textContent='';near8.slice().sort(function(a,b){return a.n-b.n}).forEach(function(r){var t=el('tr');t.appendChild(el('td','',r.g));t.appendChild(el('td','',fix(r.n)));t.appendChild(el('td','',money(r.a)));t.appendChild(el('td','',r.y));nb.appendChild(t)});
 $('gaMid').textContent=N?'The eight grants nearest your size ran from '+money(am[0])+' to '+money(am[am.length-1])+'. The middle was '+money(m)+'.':'';
 if(last!==S+'|'+O){last=S+'|'+O;var b=$('gaPg'),c=document.getElementById('p-'+S);b.textContent='';if(c){Array.prototype.forEach.call(c.children,function(x){var z=x.cloneNode(true);if(z.tagName==='H3'){var h=el('p','ph',z.textContent);z=h}b.appendChild(z)});var k={NY:.1,CO:.2}[S];if(k&&O)b.appendChild(el('p','','Your share: a '+k*100+'% match on a '+money(O)+' project is '+money(O*k)+'.'))}
  else if(S){b.appendChild(el('p','tag n','Nothing found yet'));b.appendChild(el('p','','We have not found a state grant in '+(S==='DC'?'the District of Columbia':st)+' that names permit software. That does not mean there is none.'));b.appendChild(el('p','','Ask your municipal league and your regional planning agency: "Which technology, shared service or housing grants can pay for software?" Those are the three kinds that paid in other states.'))}
  else b.appendChild(el('p','','Pick your state to see what we found.'))}
 var o=['Grant draft: online permits for '+P+abbr,'','PURPOSE',P+abbr+' asks for '+(O?money(O):'[amount]')+' to put permits online. '+(N?'About '+fix(N)+' people live here. ':'')+(Q?'We handle about '+fix(Q)+' permits a year.':'[say how many permits you handle a year]')];
 o.push(why.length?'Today:'+NL+bul(why):'[name what is going wrong today]',part.length?'The money would pay for:'+NL+bul(part):'[say what the money would buy]');
 if(X)o.push('','WHO IS WORKING TOGETHER',P+' and '+X+' would share one system. We would split the set-up work and use the same forms.');
 o.push('','WHAT WILL GET BETTER','People could apply, pay and check their status at any hour.');
 if(D&&T)o.push('A normal permit takes about '+fix(D)+' days today. Our goal is '+fix(T)+' days within a year of launch.');else o.push('[add how long a permit takes today, and your goal]');
 if(why.some(function(w){return /same facts/.test(w)}))o.push('Staff would type each fact one time.');if(why.some(function(w){return /cannot report/.test(w)}))o.push('We could show the public how long permits take.');
 o.push('','WHAT IT COSTS AFTER THE GRANT',Y?'The system costs about '+money(Y)+' a year to keep.'+(Q?' That is about '+cash(Y/Q)+' for each permit.':''):'[add the yearly price]',W||'[say who pays the yearly price]');
 o.push('','HOW WE WILL KNOW IT WORKED','We will write down today\'s numbers before we start. Six months after launch we will report:'+NL+bul(['Days from application to permit'+(D?', now about '+fix(D):''),'The share of permits that come in online','Calls and visits from people asking about their status']));
 o.push('','BUDGET','One-time cost: '+(O?money(O):'[amount]')+'. '+(U?'This comes from '+U.replace(/^(A|An|The|Our|Two|Three)\b/,function(x){return x.toLowerCase()}).replace(/\.$/,'')+'.':'[say where the price comes from]'));
 o.push('','TIMELINE');if(M>=4){var a=Math.max(1,Math.round(M*.2)),b2=Math.max(a+1,Math.round(M*.55)),c2=Math.max(b2+1,Math.round(M*.85));if(c2>=M)c2=M-1;if(b2>=c2)b2=c2-1;if(a>=b2)a=b2-1;o.push('- '+span(1,a)+': pick the system and sign the contract.','- '+span(a+1,b2)+': set it up and clean the old records.','- '+span(b2+1,c2)+': test it with real permits and train staff.','- '+span(c2+1,M)+': go live, fix what breaks and report the numbers.')}else o.push(M>0?'The work takes '+M+(M===1?' month.':' months.'):'[add how many months it will take]');
 if(am.length)o.push('','WHAT PLACES OUR SIZE GOT','Eight places near our size got a state grant for a permit system. The grants ran from '+money(am[0])+' to '+money(am[am.length-1])+'. The middle was '+money(m)+'. Three of them:',near8.slice(0,3).map(function(r){return '- '+r.g+', '+fix(r.n)+' people: '+money(r.a)+' in '+r.y+'.'}).join(NL),'Source: public award lists from three states, gathered at g3c.io/permit-software-grants.');
 out=o.join(NL);$('tkO').textContent=out};
CHECK=function(){var S=$('gaS').value,O=num('gaO'),M=num('gaM'),a=[];if(!$('gaW').value)a.push('Most funders ask who pays after the grant ends. Pick an answer in box 3.');
 if(S==='MA'){if(O>200000)a.push('Massachusetts looks at requests up to $200,000.');if(M>18)a.push('Massachusetts wants the work done within 18 months.')}
 if(S==='NY'&&!txt('gaX'))a.push('New York wants two or more local governments on one application. Add a neighbor in box 1.');if(S==='CO'&&O>300000)a.push('Colorado suggests $300,000 as the top amount.');return a};
act('tkX',function(){return out},function(t){copy(t,$('tkO'))});act('tkZ',function(){return out},function(t){printText(t,'Grant draft')});act('tkR',function(){return out},function(t){word(t,'permit-system-grant-draft')});
var cz=get('g3c-cost');if(cz){var zb=el('button','o','Use my five-year cost: '+cz.n);zb.type='button';zb.addEventListener('click',function(){[['gaO',cash(cz.s)],['gaY',cash(cz.y)],['gaQ',cz.q?fix(cz.q):'']].forEach(function(x){if(x[1]){$(x[0]).value=x[1];delete SM[x[0]]}});keep();draw();strip();say('The prices from '+cz.n+' are in.')});$('gaPull').hidden=false;$('gaPull').appendChild(zb)}
var go_=function(){read_();start('See my draft')};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go_);else go_();
