// One small file per state: a finer outline and the county lines, in the same flat picture as the national map. node states.js OUTDIR
const fs=require('fs'),d3=require('d3-geo'),topo=require('topojson-client');
const us=JSON.parse(fs.readFileSync(__dirname+'/node_modules/us-atlas/counties-10m.json'));
const F={'01':'AL','02':'AK','04':'AZ','05':'AR','06':'CA','08':'CO','09':'CT','10':'DE','11':'DC','12':'FL','13':'GA','15':'HI','16':'ID','17':'IL','18':'IN','19':'IA','20':'KS','21':'KY','22':'LA','23':'ME','24':'MD','25':'MA','26':'MI','27':'MN','28':'MS','29':'MO','30':'MT','31':'NE','32':'NV','33':'NH','34':'NJ','35':'NM','36':'NY','37':'NC','38':'ND','39':'OH','40':'OK','41':'OR','42':'PA','44':'RI','45':'SC','46':'SD','47':'TN','48':'TX','49':'UT','50':'VT','51':'VA','53':'WA','54':'WV','55':'WI','56':'WY'};
const P=d3.geoAlbersUsa().scale(1300).translate([487.5,305]);const out=process.argv[2];fs.mkdirSync(out,{recursive:true});
const r=v=>Math.round(v*100)/100;let tot=0,big=[];
function line(pts,eps,close){let o='',lx,ly,n=0,keep=[];for(const p of pts){const q=P(p);if(!q)continue;if(n&&Math.hypot(q[0]-lx,q[1]-ly)<eps)continue;keep.push(q);lx=q[0];ly=q[1];n++}
 const last=P(pts[pts.length-1]);if(!close&&last&&keep.length&&Math.hypot(last[0]-lx,last[1]-ly)>eps/4)keep.push(last);if(keep.length<2)return'';
 let px=r(keep[0][0]),py=r(keep[0][1]);o='M'+px+','+py;for(const q of keep.slice(1)){const x=r(q[0]),y=r(q[1]);const dx=r(x-px),dy=r(y-py);o+='l'+dx+(dy<0?'':',')+dy;px=x;py=y}return o.replace(/([ ,l-])0\./g,'$1.')+(close?'z':'')}
const B={};
for(const g of us.objects.states.geometries){const s=F[g.id];if(!s)continue;const f=topo.feature(us,g);const polys=f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;
 let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;for(const p of polys)for(const ring of p)for(const c of ring){const q=P(c);if(!q)continue;x0=Math.min(x0,q[0]);x1=Math.max(x1,q[0]);y0=Math.min(y0,q[1]);y1=Math.max(y1,q[1])}
 const eps=Math.max(x1-x0,y1-y0)/650;let o='';for(const p of polys)for(const ring of p)o+=line(ring,eps,true);
 const geos=us.objects.counties.geometries.filter(c=>c.id.slice(0,2)===g.id);const m=topo.mesh(us,{type:'GeometryCollection',geometries:geos},(a,b)=>a!==b);let c='';for(const l of m.coordinates)c+=line(l,eps,false);
 B[s]=[r(x0),r(y0),r(x1),r(y1)];const j=JSON.stringify({o,c});fs.writeFileSync(out+'/'+s+'.json',j);tot+=j.length;big.push([s,j.length])}
fs.writeFileSync(__dirname+'/bbox.json',JSON.stringify(B));big.sort((a,b)=>b[1]-a[1]);console.log('files',big.length,'total',tot,'largest',big.slice(0,6).join(' '),'smallest',big.slice(-3).join(' '),JSON.stringify(B.RI),JSON.stringify(B.DC),JSON.stringify(B.AK));
