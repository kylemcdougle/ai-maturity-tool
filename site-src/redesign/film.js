// The home page film. Frames come in one file, sorted so a rough version works first.
(function(){
var d=document,q=function(s){return d.querySelector(s)},T=q('#tour'),cv=q('#tourcv'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;
var con=navigator.connection||{},flat=function(){T.classList.add('flat')};
var V='',took='',t0=0,town=q('#town'),save=q('#save');
var DAYS=[['Kansas City',4],['Baton Rouge',15],['Mesa',17],['Austin',49],['Norfolk',49],['New Orleans',64],['Cincinnati',64],['Montgomery County, Maryland',69],['Chicago',69],['Seattle',167],['Los Angeles',265],['Honolulu',326],['San Francisco',356],['New York City, from only 26 permits',448]];
var RULES=[['Nevada',__NV],['Utah',__UT],['Colorado',__CO],['Kansas',__KS],['Missouri',__MO],['Illinois',__IL],['Indiana',__IN],['Ohio',__OH],['Pennsylvania',__PA],['New York',__NY],['California',__CA]].sort(function(a,b){return a[1]-b[1]});
var cl=function(x){return Math.min(1,Math.max(0,x))};
function put(id,big,small){var e=q(id);if(e===null)return;var h=big+'|'+small;if(e.dataset.h===h)return;e.dataset.h=h;e.querySelector('b').textContent=big;e.querySelector('span').textContent=small}
function time(ms){var s=Math.max(1,Math.round(ms/1000)),m=Math.floor(s/60),r=s%60,o=[];if(m)o.push(m+(m===1?' minute':' minutes'));if(r||!m)o.push(r+(r===1?' second':' seconds'));return o.join(' ')}
if(town)town.addEventListener('input',function(){V=town.value.trim().slice(0,40);dirty=true});
var dirty=true;
// ---- the saved permit
function card(img){
  var c=d.createElement('canvas');c.width=1080;c.height=1350;var x=c.getContext('2d'),K=PCARD;
  x.drawImage(img,0,0,1080,1350);paper(x,K,1080,1350,1,true);
  c.toBlob(function(b){
    if(!b)return;var f=new File([b],'my-g3c-permit.png',{type:'image/png'});
    var dl=function(){var a=d.createElement('a');a.href=URL.createObjectURL(b);a.download='my-g3c-permit.png';a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},5000)};
    if(matchMedia('(pointer:coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f]}).catch(function(e){if(e.name!=='AbortError')dl()});else dl();
  },'image/png');
}
var PCARD=PAPERHERE,stampI=new Image();stampI.src=T.dataset.stamp;
if(save)save.addEventListener('click',function(){var i=new Image();i.onload=function(){card(i)};i.src=T.dataset.card});
// draw the town and the stamp on the paper. K: four corners 0..1, tl tr br bl
function paper(x,K,w,h,st,full){
  var ax=K[0][0]*w,ay=K[0][1]*h,ux=(K[1][0]-K[0][0])*w,uy=(K[1][1]-K[0][1])*h,vx=(K[3][0]-K[0][0])*w,vy=(K[3][1]-K[0][1])*h;
  x.save();x.transform(ux/1200,uy/1200,vx/1600,vy/1600,ax,ay);x.globalCompositeOperation='multiply';x.fillStyle='#1d2170';x.textBaseline='alphabetic';
  var s=V||'Your town',z=80;x.font=z+'px "Dela Gothic One",sans-serif';var m=x.measureText(s).width;if(m>1070)x.font=z*1070/m+'px "Dela Gothic One",sans-serif';x.globalAlpha=V?1:.4;x.fillText(s,64,416);
  if(full&&took){x.globalAlpha=1;x.font='700 40px "Public Sans",sans-serif';x.fillText('Time to approve: '+took,64,1010)}
  if(st>0&&stampI.complete&&stampI.naturalWidth){var k=1+(1-st)*.8;x.globalAlpha=cl(st*1.4)*.93;x.translate(600,1235);x.rotate(-.13);x.scale(k*1.12,k*1.12);x.drawImage(stampI,-450,-130,900,260)}
  x.restore();
}
if(still||con.saveData||!cv.getContext||!window.createImageBitmap||!window.ReadableStream){flat();return}
// ---- where each part of the page sits in the film
var STOPS=[].slice.call(T.querySelectorAll('.stop')),TT=[0,.10,.27,.43,.57,.70,.80,1],Y=[],W=0,H=0,tall=null,X=cv.getContext('2d'),dpr=1;
function size(){
  var cw=cv.clientWidth,ch=cv.clientHeight;if(cw!==W||ch!==H){W=cw;H=ch;dpr=Math.min(devicePixelRatio||1,W>900?1.5:2);cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr)}
  var o=T.getBoundingClientRect().top+scrollY;Y=STOPS.map(function(s){return s.offsetTop+o-71});Y[0]=o-71;Y.push(o+T.offsetHeight-innerHeight);dirty=true;sy=-1;
  var n=W/H<.86;if(tall!==n){tall=n;load()}
}
function want(){var y=scrollY,i=0;while(i<Y.length-2&&y>=Y[i+1])i++;return TT[i]+(TT[i+1]-TT[i])*cl((y-Y[i])/Math.max(1,Y[i+1]-Y[i]))}
// ---- frames
var P=null,run=0;
function load(){
  var me=++run,url=tall?T.dataset.tall:T.dataset.wide;P=null;var buf=new Uint8Array(1048576),n=0,head=null,got=0,base=0;
  fetch(url).then(function(r){
    if(!r.ok||!r.body)throw 0;var R=r.body.getReader();
    var step=function(o){
      if(me!==run){R.cancel();return}
      if(o.value){if(n+o.value.length>buf.length){var b=new Uint8Array(Math.max(buf.length*2,n+o.value.length));b.set(buf.subarray(0,n));buf=b}buf.set(o.value,n);n+=o.value.length}
      if(!head&&n>4){var L=buf[0]+buf[1]*256+buf[2]*65536;if(n>=4+L){head=JSON.parse(new TextDecoder().decode(buf.subarray(4,4+L)));base=4+L;P={h:head,b:new Array(head.n),m:new Map(),w:new Set()}}}
      if(head)while(got<head.order.length&&n>=base+head.at[got+1]){P.b[head.order[got]]=new Blob([buf.slice(base+head.at[got],base+head.at[got+1])],{type:head.type});got++;dirty=true}
      if(o.done){if(!head||got<head.order.length)throw 0;return}
      return R.read().then(step)};
    return R.read().then(step)}).catch(function(){if(me===run&&(!P||!P.m.size))flat()});
}
function near(i){if(!P)return-1;for(var k=0;k<P.h.n;k++){if(i-k>=0&&P.b[i-k])return i-k;if(i+k<P.h.n&&P.b[i+k])return i+k}return-1}
function get(i,pri){ // decoded picture, or start decoding it
  if(i<0||!P)return null;var m=P.m;if(m.has(i)){var v=m.get(i);m.delete(i);m.set(i,v);return v}
  if(P.b[i]&&!P.w.has(i)&&(P.w.size<(pri?6:3))){P.w.add(i);var p=P;createImageBitmap(P.b[i]).then(function(b){p.w.delete(i);m.set(i,b);while(m.size>(tall?28:22)){var k=m.keys().next().value;var o=m.get(k);m.delete(k);if(o.close)o.close()}dirty=true},function(){p.w.delete(i);p.b[i]=null})}
  return null}
function best(i){var m=P.m,r=-1,g=1e9;m.forEach(function(v,k){var a=Math.abs(k-i);if(a<g){g=a;r=k}});return r}
function blit(b,a){var s=Math.max(cv.width/b.width,cv.height/b.height),w=b.width*s,h=b.height*s,x=(cv.width-w)*(tall?.5:.62),y=(cv.height-h)*(tall?.3:.45);X.globalAlpha=a;X.drawImage(b,x,y,w,h);X.globalAlpha=1;return[x,y,w,h]}
var cur=-1,st=0,vel=0,last=0,seen=true,sy=-1;
// words fade as they arrive and leave, so they never sit on a bright picture
var SL=STOPS.map(function(s){return s.querySelector('.slip')}),phone=matchMedia('(max-width:899px)');
function fade(){var vh=innerHeight;SL.forEach(function(e,i){var r=e.getBoundingClientRect(),o=1;if(r.bottom<0||r.top>vh)return;
  if(phone.matches){var up=vh-r.bottom;if(up>24)o=1-(up-24)/150}
  else{var d2=71-r.top;if(d2>40)o=1-(d2-40)/260;else if(d2<-40&&i>0)o=1-(-d2-40)/(vh*.72)}
  o=Math.round(cl(o)*50)/50;if(e.dataset.o!==String(o)){e.dataset.o=o;e.style.opacity=o}})}
function draw(now){
  requestAnimationFrame(draw);if(!seen||d.hidden)return;
  if(scrollY!==sy){sy=scrollY;fade()}
  if(!P)return;
  var dt=Math.min(60,now-last||16);last=now;var g=Math.round(want()*(P.h.n-1))/(P.h.n-1);if(cur<0)cur=g;var pv=cur;cur+=(g-cur)*(1-Math.exp(-dt/110));if(Math.abs(g-cur)<.00025)cur=g;vel=cur-pv;
  var goal=cur>.985?1:0,ps=st;st=goal?Math.min(1,st+dt/190):Math.max(0,st-dt/140);
  if(goal&&!took&&t0){took=time(now-t0);put('#took',took,'from application to approval.')}
  if(!t0&&scrollY>30)t0=now;
  if(vel===0&&!dirty&&ps===st)return;
  dirty=false;var f=cur*(P.h.n-1),i=Math.floor(f),a=f-i,A=near(i),B=near(Math.min(P.h.n-1,i+1)),dir=vel<0?-1:1,ia=get(A,true),ib=a>.02?get(B,true):null;
  for(var k=1;k<7;k++){var j=near(Math.min(P.h.n-1,Math.max(0,i+dir*k+(dir>0?1:0))));get(j,false)}
  var r=null;if(ia){r=blit(ia,1);if(ib&&B!==A)blit(ib,a)}else{var z=best(i);if(z<0)return;r=blit(ib||P.m.get(z),1);dirty=true}
  T.classList.add('on');
  var K=P.h.paper;if(cur>K.from){var u=(cur-K.from)/(1-K.from)*(K.q.length-1),e=Math.min(K.q.length-2,Math.floor(u)),v=u-e,C=[0,1,2,3].map(function(c){return[(r[0]+r[2]*(K.q[e][c][0]*(1-v)+K.q[e+1][c][0]*v))/cv.width,(r[1]+r[3]*(K.q[e][c][1]*(1-v)+K.q[e+1][c][1]*v))/cv.height]});paper(X,C,cv.width,cv.height,st,false)}
  // the numbers that count along
  var w=cl((cur-.115)/.13),x=DAYS[Math.min(DAYS.length-1,Math.floor(w*DAYS.length))];put('#rd1',x[1]+' days',x[0]);
  var y=cl((cur-.285)/.125),z2=RULES[Math.min(RULES.length-1,Math.floor(y*RULES.length))];put('#rd2',z2[1]+',000','rule words in '+z2[0]);
}
new IntersectionObserver(function(e){seen=e[0].isIntersecting;dirty=true}).observe(T);
if(d.fonts&&d.fonts.load){d.fonts.load('88px "Dela Gothic One"').then(function(){dirty=true})}
stampI.onload=function(){dirty=true};
addEventListener('resize',size);size();requestAnimationFrame(draw);setTimeout(size,1500);
})();
