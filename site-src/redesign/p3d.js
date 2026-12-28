// Living photos: each picture has a depth map, so it moves like a slow camera push. Falls back to the plain picture.
// One hidden 3D canvas draws every picture and copies it to an ordinary canvas on the page.
(function(){
var d=document,con=navigator.connection||{};if(matchMedia('(prefers-reduced-motion:reduce)').matches||con.saveData||!window.IntersectionObserver)return;
var U='/wp-content/uploads/2026/12/g3c-photo-',L=[],run=false,G=null,cv=null,Q=null,dead=false,sc=1.5,slow=0,last=0;
// a computer that can't keep up gets smaller drawings first, then the plain pictures
function off(){dead=true;G=null;L.forEach(function(p){var c=p.cv;p.a=null;p.cv=null;if(c){c.style.cssText='animation:none;transition:opacity .5s;opacity:1';requestAnimationFrame(function(){c.style.opacity=0});setTimeout(function(){c.remove()},600)}})}
function pace(t){var e=t-last;last=t;if(e>400||!G)return;if(e>42)slow++;else if(slow>0)slow-=.5;if(slow>26){slow=0;if(sc>1){sc=.7;L.forEach(function(p){p.w=0})}else off()}}
var VS='attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;gl_Position=vec4(a,0.,1.);}';
var FS='precision highp float;varying vec2 v;uniform sampler2D c,z;uniform vec2 s,o,m;uniform float k,f;float D(vec2 p){return texture2D(z,p).r;}void main(){vec2 u=vec2(v.x,1.-v.y)*s+o;vec2 q=u;for(int i=0;i!=7;i++){float e=D(q)-f;q=u+(vec2(.62,.5)-u)*k*(e+.42)+m*e;}gl_FragColor=texture2D(c,clamp(q,.001,.999));}';
function img(u,ok){var i=new Image();i.onload=function(){ok(i)};i.src=u}
function gl(){
  if(G||dead)return G;cv=d.createElement('canvas');var g=cv.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true,powerPreference:'low-power',failIfMajorPerformanceCaveat:true});if(!g){dead=true;return null}
  var sh=function(t,s){var x=g.createShader(t);g.shaderSource(x,s);g.compileShader(x);return x},pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,VS));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS)){dead=true;return null}g.useProgram(pr);
  g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);var l=g.getAttribLocation(pr,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
  var q=function(n){return g.getUniformLocation(pr,n)};g.uniform1i(q('c'),0);g.uniform1i(q('z'),1);g.uniform1f(q('f'),.45);Q={s:q('s'),o:q('o'),m:q('m'),k:q('k')};
  cv.addEventListener('webglcontextlost',off);G=g;return g}
function tex(g,i){var t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]].forEach(function(e){g.texParameteri(g.TEXTURE_2D,e[0],e[1])});g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,i);return t}
function start(p){
  if(p.on||dead)return;p.on=true;img(U+p.n+'.webp',function(a){img(U+p.n+'-depth.webp',function(b){
    var g=gl();if(!g)return;g.activeTexture(g.TEXTURE0);p.a=tex(g,a);p.b=tex(g,b);p.r=a.width/a.height;p.cv=d.createElement('canvas');p.x2=p.cv.getContext('2d');p.w=0;p.box.appendChild(p.cv)})})}
function pos(p){var c=getComputedStyle(p.box);p.x=parseFloat(c.getPropertyValue('--x'))/100;p.y=parseFloat(c.getPropertyValue('--y'))/100;if(p.x!==p.x)p.x=.62;if(p.y!==p.y)p.y=.6}
function draw(t){
  if(dead){run=false;return}var any=false,H=innerHeight;pace(t);L.forEach(function(p){
    if(!p.vis)return;any=true;if(!p.a||!G)return;var b=p.sec.getBoundingClientRect(),n=p.nx?p.nx.getBoundingClientRect().top:H;if(b.top>H||b.bottom<71||n<=72)return;
    var w=p.box.clientWidth,h=p.box.clientHeight,g=G;if(!w)return;
    if(w!==p.w||h!==p.h){p.w=w;p.h=h;pos(p);var r=Math.min(devicePixelRatio||1,sc);p.pw=Math.round(w*r);p.ph=Math.round(h*r);p.cv.width=p.pw;p.cv.height=p.ph;p.sx=p.sy=1;var A=w/h;if(A>p.r)p.sy=p.r/A;else p.sx=A/p.r;if(p.pw>cv.width)cv.width=p.pw;if(p.ph>cv.height)cv.height=p.ph}
    g.viewport(0,0,p.pw,p.ph);g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,p.a);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,p.b);
    g.uniform2f(Q.s,p.sx,p.sy);g.uniform2f(Q.o,(1-p.sx)*p.x,(1-p.sy)*p.y);
    var go=Math.min(1,Math.max(0,(71-b.top+H*.5)/(b.height*.75+H*.5)));p.t=p.t===undefined?go:p.t+(go-p.t)*.12;
    g.uniform1f(Q.k,.015+p.t*.15);g.uniform2f(Q.m,Math.sin(t/4300+p.i)*.0075,Math.cos(t/5600+p.i*2)*.0035);g.drawArrays(g.TRIANGLES,0,3);p.x2.drawImage(cv,0,cv.height-p.ph,p.pw,p.ph,0,0,p.pw,p.ph)});
  run=any;if(any)requestAnimationFrame(draw)}
var io=new IntersectionObserver(function(E){E.forEach(function(e){var p=e.target.g3p;p.vis=e.isIntersecting;if(p.vis)start(p)});if(!run){run=true;requestAnimationFrame(draw)}},{rootMargin:'30% 0px'});
function add(box,sec,n,nx){var p={box:box,sec:sec,n:n,nx:nx,i:L.length};L.push(p);sec.g3p=p;io.observe(sec)}
var op=d.querySelector('#page .wp-block-group');if(op&&window.G3OP){var b=d.createElement('div');b.className='g3op';b.setAttribute('aria-hidden','true');op.insertBefore(b,op.firstChild);add(b,op,window.G3OP,null)}
[].forEach.call(d.querySelectorAll('.g3w .sec'),function(s){add(s.querySelector('.pic'),s,s.dataset.p,s.nextElementSibling)});
})();
