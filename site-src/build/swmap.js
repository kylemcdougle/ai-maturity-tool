var W=document.getElementById('sw');if(!W)return;
var UU='https://kylemcdougle.github.io/ai-maturity-tool/data/',NS='http://www.w3.org/2000/svg';
var q=function(s){return W.querySelector(s)},svg=q('svg'),gD=q('#sd'),gL=q('#sl'),gZ=q('#sz'),tip=q('#st'),card=q('#sc');
var R=[],P=[],BX={},NM={},C=[],cur=[],nat=[],view=[0,0,975,610],st='',pk=-1,show='',L0=innerWidth<700?10:20,lim=L0,raf=0,busy=false;
var hov=matchMedia('(hover:hover)').matches,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
[].forEach.call(q('#ss').options,function(o){if(o.value)NM[o.value]=o.text});
var E=function(t,c,k,o){var e=document.createElement(t);if(c)e.className=c;(k||[]).forEach(function(x){if(x!=='')e.append(x)});Object.keys(o||{}).forEach(function(n){e.setAttribute(n,o[n])});return e};
var num=function(n){return n.toLocaleString('en-US')};
var mk=function(t,o,p){var e=document.createElementNS(NS,t);Object.keys(o).forEach(function(k){e.setAttribute(k,o[k])});p.appendChild(e);return e};
var kind=function(r){return r.k==='County'?'o':r.k==='State'||r.k==='Regional'?'s':'c'};
var size=function(r){return !r.m?0:r.m<1e4?1:r.m<5e4?2:r.m<25e4?3:4};
var news=function(r){return r.l.some(function(x){return /^(News|Meeting)/.test(x[0])})};
var ok=function(r){
  var t=q('#sq').value.trim().toLowerCase(),a=q('#sp').value,k=q('#sk').value,m=+q('#sv').value;
  if(a!==''&&r.p!==+a)return false;
  if(st&&r.s!==st)return false;
  if(k&&kind(r)!==k)return false;
  if(m&&size(r)!==m)return false;
  if(show==='z'&&!r.z)return false;
  if(show==='c'&&!r.c)return false;
  if(show==='n'&&!news(r))return false;
  return !t||(r.g+' '+NM[r.s]+' '+r.w+' '+r.b).toLowerCase().indexOf(t)>-1};
var filt=function(){return !!(q('#sp').value!==''||q('#sk').value||q('#sv').value||q('#sq').value.trim()||show)};
var scale=function(v){return Math.min(svg.clientWidth/v[2],svg.clientHeight/v[3])};
// push dots apart until they can be told from each other, but keep them near home
var relax=function(L,d){var a=L.map(function(p){return[p[0],p[1]]}),n,i,j,x,y,h,m;
  for(n=0;n<80;n++){for(i=0;i<a.length;i++){for(j=i+1;j<a.length;j++){x=a[j][0]-a[i][0];y=a[j][1]-a[i][1];if(Math.abs(x)>d||Math.abs(y)>d)continue;h=Math.sqrt(x*x+y*y);if(h>=d)continue;if(h<1e-6){x=Math.cos(i+j*7);y=Math.sin(i+j*7);h=1}m=(d-Math.min(h,d*.999))*.32/h;a[i][0]-=x*m;a[i][1]-=y*m;a[j][0]+=x*m;a[j][1]+=y*m}}
    for(i=0;i<a.length;i++){a[i][0]+=(L[i][0]-a[i][0])*.03;a[i][1]+=(L[i][1]-a[i][1])*.03}}return a};
var place=function(s,k){
  if(!s){var big=svg.clientWidth>560;if(nat.w!==big){var L=R.filter(function(r){return r.s!=='RI'}),a=relax(L.map(function(r){return[r.x,r.y]}),big?9.2:11);nat=[];nat.w=big;var n=0;R.forEach(function(r){nat.push(r.s==='RI'?[r.x,r.y,0]:[a[n][0],a[n++][1],big?4.4:2.9])})}return nat.map(function(p){return p.slice()})}
  var I=[],o=R.map(function(r,i){if(r.s===s)I.push(i);return[r.x,r.y,3]}),b=relax(I.map(function(i){return[R[i].x,R[i].y]}),17/k);
  I.forEach(function(i,n){o[i]=[b[n][0],b[n][1],8]});return o};
var draw=function(){svg.setAttribute('viewBox',view.map(function(n){return n.toFixed(3)}).join(' '));var k=scale(view);
  cur.forEach(function(p,i){var c=C[i];c.setAttribute('cx',p[0].toFixed(3));c.setAttribute('cy',p[1].toFixed(3));c.setAttribute('r',(p[2]*(i===pk?1.35:1)/k).toFixed(4))});
  q('#ri g').setAttribute('transform','translate(944,228) scale('+(svg.clientWidth>560?1:.8)/k+')')};
var label=function(){gL.textContent='';if(!st||busy)return;var k=scale(view),w=svg.clientWidth,h=svg.clientHeight,B=[],I=[];
  R.forEach(function(r,i){if(r.s===st&&ok(r))I.push(i)});
  var at=function(i){return[(cur[i][0]-view[0])*k,(cur[i][1]-view[1])*k]},D=I.map(at);
  I.sort(function(a,b){return(b===pk)-(a===pk)||R[b].m-R[a].m});
  I.forEach(function(i){var p=at(i),n=R[i].g,l=n.length*6.9+6,x=p[0],y=p[1],T=[[x+12,y-8],[x-12-l,y-8],[x-l/2,y-27],[x-l/2,y+11],[x+4,y-25],[x-l-4,y-25],[x+4,y+9],[x-l-4,y+9],[x-l/2,y-42],[x-l/2,y+26]];
    T.some(function(t){var b=[t[0],t[1],t[0]+l,t[1]+16];if(b[0]<2||b[1]<2||b[2]>w-2||b[3]>h-2)return false;
      if(B.some(function(o){return b[0]<o[2]&&b[2]>o[0]&&b[1]<o[3]&&b[3]>o[1]}))return false;
      if(D.some(function(d){return d[0]+7>b[0]&&d[0]-7<b[2]&&d[1]+7>b[1]&&d[1]-7<b[3]}))return false;
      B.push(b);var g=mk('g',{transform:'translate('+(view[0]+b[0]/k)+','+(view[1]+b[1]/k)+') scale('+1/k+')'},gL);mk('text',{x:3,y:12.5},g).textContent=n;return true})})};
var fit=function(b){var A=svg.clientWidth/svg.clientHeight,w=Math.max(b[2]-b[0],5),h=Math.max(b[3]-b[1],5),x=(b[0]+b[2])/2,y=(b[1]+b[3])/2;w*=1.2;h*=1.2;if(w/h>A)h=w/A;else w=h*A;return[x-w/2,y-h/2,w,h]};
var shape=function(s){gZ.textContent='';[].forEach.call(W.querySelectorAll('#sg path'),function(p){var me=p.getAttribute('data-s')===s;p.style.display='';p.setAttribute('class',s?(me?'s on':'s dim'):'s')});
  if(!s)return;fetch(UU+'map/'+s+'.json').then(function(r){return r.ok?r.json():null}).then(function(j){if(!j||st!==s)return;mk('path',{'class':'s on',d:j.o,'data-s':s},gZ);mk('path',{'class':'cy',d:j.c},gZ);var c=q('#sg [data-s='+s+']');if(c)c.style.display='none'}).catch(function(){})};
var move=function(){cancelAnimationFrame(raf);gL.textContent='';var to=st?fit(BX[st]):[0,0,975,610],a=cur.length?cur:place('',1),v=view.slice(),b=place(st,scale(to)),t0=0;
  W.classList.toggle('z',!!st);shape(st);busy=true;q('#sb').hidden=!st;
  var end=function(){view=to;cur=b;busy=false;draw();label()};if(calm||document.hidden)return end();
  var step=function(t){if(!t0)t0=t;var u=Math.min(1,(t-t0)/650),e=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;if(u>=1)return end();
    view=v.map(function(n,i){return n+(to[i]-n)*e});cur=a.map(function(p,i){return p.map(function(n,j){return n+(b[i][j]-n)*e})});draw();raf=requestAnimationFrame(step)};raf=requestAnimationFrame(step)};
var ST={p:'Bought or planned. We did not confirm that it is live.',o:'From an older record. It may have changed.'};
var who=function(r){return(r.k==='State'?'State office':r.k==='Regional'?'Regional office':r.k)+(r.k==='State'?' in ':', ')+NM[r.s]+(r.m?', '+num(r.m)+' people':'')};
var links=function(r){return r.l.map(function(x){return E('a','',[x[0]],{href:x[1],target:'_blank',rel:'noopener'})})};
var lk=function(i){return E('button','lk',[R[i].g],{type:'button','data-i':i})};
var bt=function(t,a){return E('button','',[t],{type:'button','data-a':a})};
var face=function(M){var r=R[pk],H=[],n,one=M.length===1;
  var fact=function(t,v){return[E('dt','',[t]),E('dd',v?'':'no',[v||'We did not find this.'])]};
  if(r)H=[E('p','kd',[who(r)]),E('h3','',[r.g]),E('p','big',[r.w]),ST[r.t]?E('p','kd',[ST[r.t]]):'',E('dl','',fact('Before',r.b).concat(fact('Started',r.d),fact('Price or grant',r.c),r.n?fact('Note',r.n):[])),E('p','ln',[E('b','',['Read it yourself'])].concat(links(r))),E('p','bt',[bt('Who else uses '+P[r.p]+'?','p'),st===r.s?'':bt('See '+NM[r.s],'s')])];
  else if(!M.length){n=st&&!filt();H=[E('h3','',[n?NM[st]:'Nothing here yet']),E('p','',[n?'We have no places here yet.':'No place matches all of that. Try fewer choices.']),E('p','bt',[bt('Show everything','x')])]}
  else{var by={},S={};M.forEach(function(i){var k=P[R[i].p];(by[k]=by[k]||[]).push(i);S[R[i].s]=(S[R[i].s]||0)+1});
    var K=Object.keys(by).sort(function(a,b){return a.toLowerCase()<b.toLowerCase()?-1:1}),Z=Object.keys(S).sort(function(a,b){return S[b]-S[a]||(NM[a]>NM[b]?1:-1)});
    H=[E('h3','',[st?NM[st]:K.length===1?K[0]:show?q('[data-f='+show+']').textContent:'Places that match']),E('p','kd',[M.length+(one?' place':' places')+(st?'':' in '+Z.length+(Z.length===1?' state':' states'))+'. '+(st?'Tap a dot or a name.':'Tap a state to zoom in.')])];
    if(st)K.forEach(function(k){var L=by[k],c=[E('b','',[k])];L.slice(0,9).forEach(function(i,n){if(n)c.push(', ');c.push(lk(i))});if(L.length>9)c.push(', and '+(L.length-9)+' more in the list');H.push(E('p','gr',c))});
    else H.push(E('p','sl',Z.map(function(s){return E('span','',[E('button','lk',[NM[s]],{type:'button','data-s':s}),' '+S[s]])})))}
  card.replaceChildren.apply(card,H.filter(function(x){return x}))};
var cell=function(l,t){return E('td',t?'':'no',[t||'Not found'],{'data-l':l})};
var rich=function(r){return(r.b?2:0)+(r.c?2:0)+(r.d?1:0)+(news(r)?1:0)};
var list=function(M){M=M.slice().sort(function(a,b){return rich(R[b])-rich(R[a])||a-b});var t=q('#sr');
  t.replaceChildren.apply(t,M.slice(0,lim).map(function(i){var r=R[i];return E('tr','',[E('td','',[lk(i),E('small','',[who(r)])]),E('td','',[E('b','',[r.w]),ST[r.t]?E('small','',[r.t==='p'?'Bought or planned':'Older record']):'']),cell('Before',r.b),cell('Started',r.d),cell('Price or grant',r.c),E('td','ln',links(r),{'data-l':'Read it'})])}));
  var b=q('#sm');b.hidden=M.length<=lim;b.textContent='Show '+Math.min(30,M.length-lim)+' more'};
var all=function(){var M=[],f=filt(),ri=0,rn=0;R.forEach(function(r,i){var y=ok(r);if(y)M.push(i);if(r.s==='RI'){rn++;if(y)ri++}});
  if(pk>-1&&M.indexOf(pk)<0)pk=-1;
  C.forEach(function(c,i){var y=ok(R[i]);c.setAttribute('class','d'+(R[i].t==='p'?' pl':'')+(!y&&(f||!st)?' off':!y?' nb':f?' hit':'')+(i===pk?' pk':''))});
  if(pk>-1)gD.appendChild(C[pk]);
  q('#ri text').textContent=f?ri:rn;q('#ri').setAttribute('class',f?(ri?'hit':'off'):'');
  q('#sn').textContent=M.length?(M.length===R.length?'All '+R.length+' places.':M.length+' of '+R.length+' places.'):'No match.';
  [].forEach.call(W.querySelectorAll('[data-f]'),function(b){b.setAttribute('aria-pressed',b.getAttribute('data-f')===show)});
  face(M);list(M);if(!busy&&cur.length){draw();label()}
  var p=q('#sp').value,H=p!==''?P[+p]:st?st:show==='z'?'switches':show==='c'?'prices':show==='n'?'news':'';try{history.replaceState(null,'',location.pathname+location.search+(H?'#'+encodeURIComponent(H):''))}catch(e){}};
var setSt=function(s,i){var ch=s!==st;st=s;q('#ss').value=s;pk=i>-1?i:-1;lim=L0;all();if(ch)move()};
var near=function(e,t){if(!t)return-1;var m=svg.getScreenCTM();if(!m)return-1;var p=new DOMPoint(e.clientX,e.clientY).matrixTransform(m.inverse()),k=scale(view),b=-1,d=t/k;
  cur.forEach(function(c,i){if(!c[2]||(st&&R[i].s!==st))return;var h=Math.hypot(c[0]-p.x,c[1]-p.y);if(h<d){d=h;b=i}});return b};
svg.addEventListener('click',function(e){if(e.target.closest('#ri')&&!st)return setSt('RI');var i=near(e,st?24:hov?9:0);if(i>-1){pk=i;all();return}
  var s=e.target.getAttribute('data-s'),c=C.indexOf(e.target);if(!s&&c>-1)s=R[c].s;if(s&&s!==st)setSt(s)});
if(hov){svg.addEventListener('pointermove',function(e){var i=near(e,st?16:8),s=e.target.closest('#ri')?'RI':e.target.getAttribute('data-s'),t='';
    if(i>-1)t=R[i].g+': '+R[i].w;else if(s&&s!==st){var n=R.filter(function(r){return r.s===s}).length;t=NM[s]+': '+(n?n+(n===1?' place':' places'):'none yet')}
    tip.hidden=!t;svg.style.cursor=t?'pointer':'';if(!t)return;tip.textContent=t;var b=svg.parentNode.getBoundingClientRect(),x=e.clientX-b.left,w=tip.offsetWidth;tip.style.left=Math.max(0,Math.min(x+14,b.width-w))+'px';tip.style.top=(e.clientY-b.top-44)+'px'});
  svg.addEventListener('pointerleave',function(){tip.hidden=true})}
W.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var i=b.getAttribute('data-i'),a=b.getAttribute('data-a'),f=b.getAttribute('data-f');
  if(i!==null){var inC=card.contains(b);if(inC){pk=+i;all()}else{setSt(R[+i].s,+i);q('.top').scrollIntoView({behavior:calm?'auto':'smooth',block:'start'})}}
  else if(a==='p'){var g=R[pk].p;reset();q('#sp').value=g;setSt('')}
  else if(a==='s')setSt(R[pk].s,pk);
  else if(a==='x'){reset();setSt('')}
  else if(b.getAttribute('data-s'))setSt(b.getAttribute('data-s'));
  else if(f!==null){show=f;lim=L0;pk=-1;all()}});
var reset=function(){['#sp','#sk','#sv','#sq'].forEach(function(i){q(i).value=''});show='';pk=-1};
q('#sb').addEventListener('click',function(){setSt('')});
q('#sm').addEventListener('click',function(){var n=lim;lim+=30;all();var b=q('#sr').rows[n];if(b)b.querySelector('button').focus({preventScroll:true})});
q('#ss').addEventListener('change',function(){setSt(this.value)});
['#sp','#sk','#sv','#sq'].forEach(function(i){q(i).addEventListener('input',function(){lim=L0;pk=-1;all()})});
fetch(UU+'permit-software-map.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
  P=j.p;BX=j.b;R=j.r.map(function(a){return{g:a[0],s:a[1],k:a[2],w:a[3],p:a[4],t:a[5],b:a[6],d:a[7],c:a[8],n:a[9],l:a[10],x:a[11],y:a[12],m:a[13],z:a[14]}});
  var n=P.map(function(){return 0});R.forEach(function(r){n[r.p]++});
  P.map(function(t,i){return[t,i]}).sort(function(a,b){return a[0].toLowerCase()<b[0].toLowerCase()?-1:1}).forEach(function(x){var o=document.createElement('option');o.value=x[1];o.textContent=x[0]+' ('+n[x[1]]+')';q('#sp').appendChild(o)});
  C=R.map(function(){return mk('circle',{'class':'d'},gD)});cur=place('',1);W.classList.add('go');
  var byHash=function(){var h='';try{h=decodeURIComponent(location.hash.slice(1))}catch(e){}h={'eTRAKiT':'TRAKiT (CentralSquare)','Infor Public Sector':'Infor (Hansen)'}[h]||h;
    var g=P.indexOf(h),f={switches:'z',prices:'c',news:'n'}[h]||'';if(g<0&&!f&&!NM[h])return false;reset();if(g>-1)q('#sp').value=g;show=f;if(NM[h])setSt(h);else{all();if(st)setSt('')}return true};
  if(!byHash()){pk=R.findIndex(function(r){return r.g==='Honolulu'});all()}
  addEventListener('hashchange',function(){if(byHash())q('.top').scrollIntoView({block:'start'})});
  var w=svg.clientWidth;new ResizeObserver(function(){if(busy||svg.clientWidth===w)return;w=svg.clientWidth;view=st?fit(BX[st]):[0,0,975,610];cur=place(st,scale(view));draw();label()}).observe(svg);
}).catch(function(){q('#sn').textContent='The full list did not load. Your network may block GitHub, where we keep the file. The tables further down still work.'});
