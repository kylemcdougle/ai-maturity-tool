var memo='';
EX={get:function(){return null},set:function(){}};
var bul=function(a){return a.map(function(x){return '- '+x+'.'}).join(NL)},dot=function(s){return /[.!?]$/.test(s)?s:s+'.'};
draw=function(){
 var P=txt('cmP','[your place]'),B=txt('cmB','[who votes]'),F=txt('cmF','[your title]'),W0=txt('cmA','[your name]'),G=txt('cmG','[month and year]'),D=dayOf('cmDt');
 var S=num('cmS'),Y=num('cmY'),I=num('cmI')/100,Q=num('cmN'),H=num('cmH'),R=num('cmR'),T=num('cmT'),W=$('cmW').value;
 var why=group('why'),opt=group('opt'),met=group('met'),rsk=group('rsk');
 var five=S,y=[0,1,2,3,4].map(function(k){var c=Y*Math.pow(1+I,k);five+=c;return c}),first=S+Y,cost=first>0,own=T*R,each=Q>0?five/5/Q:0,money=function(n){return n>=100?cash(Math.round(n)):cash(n)};
 var C=[1,2].map(function(k){return{w:txt('cmC'+k),l:txt('cmL'+k)}}).filter(function(c){return c.w||c.l}),called=C.length>0&&C.every(function(c){return c.w&&c.l}),grant=/still need a plan/.test(W);
 $('cm1').textContent=cost?money(first):'?';$('cm5').textContent=cost?money(five):'?';$('cmE').textContent=each>0?cash(each):'?';
 var ok=[[why.length>0,'Pick a problem'],[cost&&W&&!grant,!cost?'Add a price':grant?'Plan the yearly price':'Pick who pays'],[met.length>0,'Pick a measure'],[rsk.length>0,'Pick a way out'],[called,C.length?'Add what they said':'Call two places']],n=0;
 Array.prototype.forEach.call($('cmQ').children,function(li,k){if(ok[k][0])n++;li.className=ok[k][0]?'y':'';li.querySelector('b').textContent=ok[k][0]?'Covered':ok[k][1]});
 var o=['MEMO','To: '+B+', '+P,'From: '+W0+', '+F,'Date: '+(D?nice(D):'[date]'),'About: A new permit and license system','','WHAT WE ARE ASKING','Approve up to '+(cost?money(first):'[amount]')+' for the first year of a new permit and license system.'+(Y>0?' The second year is about '+money(y[1])+(I>0?', and the price goes up about '+fix(I*100,1)+'% a year after that.':'.'):''),'','WHY NOW',why.length?'These problems slow us down today:'+NL+bul(why):'[name the problem this fixes]'];
 if(H*R>0)o.push('Staff lose about '+fix(H,1)+' hours a week to this. At '+cash(R)+' an hour, that is about '+money(H*R*52)+' a year in staff time. A new system will not save all of it.');
 o.push('','WHAT WE LOOKED AT',opt.length?bul(opt):'[list the choices you compared, including doing nothing]');
 if(C.length)C.forEach(function(c){o.push('We talked with '+(c.w||'[who you called]')+'. What they told us: '+(c.l?dot(c.l):'[add one lesson]'))});else o.push('[call two places your size and add what they learned]');
 o.push('','WHAT IT COSTS');
 if(cost){o.push('First year: '+money(first)+' ('+money(S)+' for setup and '+money(Y)+' for the first year of use).','Five years: about '+money(five)+(I>0?', if the price goes up '+fix(I*100,1)+'% each year.':'.'));if(each>0)o.push('That is about '+cash(each)+' for each permit or license, at '+fix(Q)+' a year.')}else o.push('[add setup and yearly prices from a written quote]');
 o.push(own>0?'Our own staff will also spend about '+fix(T)+' hours on setup, testing and training. At '+cash(R)+' an hour, that is about '+money(own)+' of time we already pay for.':'These figures leave out staff time for setup, testing and training.');
 o.push('','WHO PAYS',W||'[name the fund or the fee]','','HOW WE WILL KNOW IT WORKED',met.length?'We will write down today\'s numbers first. Then we will report back six months after launch on:'+NL+bul(met):'[pick two things to measure before you start]','','HOW WE LIMIT THE RISK',rsk.length?'Before we sign, we will ask for these terms:'+NL+bul(rsk):'[say what happens if the project fails or the price jumps]','','TIMING','Goal to go live: '+G+'.','','WHAT WE RECOMMEND','That the '+B+' approve up to '+(cost?money(first):'[amount]')+' for the first year, after our attorney and purchasing office review the contract.');
 memo=o.join(NL);$('tkO').textContent=memo;head(n===5?'All five questions are covered.':n+' of 5 questions covered.');
 var pg=pages(memo);$('cmPg').textContent=pg<=1?'Fits on one page.':'Runs to about '+(pg<1.5?'a page and a bit':Math.ceil(pg)+' pages')+'. Keep your three strongest problems and two measures to get it back to one.'};
/* bring in what the reader did in the other tools */
var K=get('g3c-calls'),V=get('g3c-contract'),calls=((K&&K.list)||[]).filter(function(c){return c.f&&c.f[0]}).slice(0,2),pull=$('cmPull');
var Z=get('g3c-cost');if(calls.length||Z||(V&&V.gaps&&V.gaps.length)){pull.hidden=false;
 if(Z){var bz=el('button','o','Use my five-year cost: '+Z.n);bz.type='button';bz.addEventListener('click',function(){[['cmS',cash(Z.s)],['cmY',cash(Z.y)],['cmI',Z.i],['cmT',fix(Z.h)],['cmR',cash(Z.r)],['cmN',Z.q?fix(Z.q):'']].forEach(function(x){if(x[1]!==''){$(x[0]).value=x[1];delete SM[x[0]]}});keep();draw();strip();say('The prices from '+Z.n+' are in the memo.')});pull.appendChild(bz)}
 if(calls.length){var b=el('button','o','Use my call notes: '+join(calls.map(function(c){return c.f[0]})));b.type='button';b.addEventListener('click',function(){calls.forEach(function(c,k){$('cmC'+(k+1)).value=c.f[0];delete SM['cmC'+(k+1)];var n=(c.q||[]).filter(function(x){return x[1]}).sort(function(a,z){return (z[0]==='Worry')-(a[0]==='Worry')})[0];if(n)$('cmL'+(k+1)).value=n[1]});keep();draw();strip();say('Your call notes are in. Trim each one to a sentence.')});pull.appendChild(b)}
 if(V&&V.gaps&&V.gaps.length){pull.appendChild(el('p','hint','Your contract check has '+V.gaps.length+(V.gaps.length===1?' gap':' gaps')+' left. The biggest: '+V.gaps[0].replace(/\.$/,'')+'.'))}}
act('tkX',function(){return memo},function(t){copy(t,$('tkO'))});act('tkZ',function(){return memo},function(t){printText(t,'Council memo')});act('tkR',function(){return memo},function(t){word(t,'council-memo')});start('See my memo');
