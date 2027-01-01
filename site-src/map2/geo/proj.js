const fs=require('fs'),d3=require('d3-geo'),topo=require('topojson-client');
const us=JSON.parse(fs.readFileSync(__dirname+'/node_modules/us-atlas/counties-10m.json'));
const FIPS={'01':'AL','02':'AK','04':'AZ','05':'AR','06':'CA','08':'CO','09':'CT','10':'DE','11':'DC','12':'FL','13':'GA','15':'HI','16':'ID','17':'IL','18':'IN','19':'IA','20':'KS','21':'KY','22':'LA','23':'ME','24':'MD','25':'MA','26':'MI','27':'MN','28':'MS','29':'MO','30':'MT','31':'NE','32':'NV','33':'NH','34':'NJ','35':'NM','36':'NY','37':'NC','38':'ND','39':'OH','40':'OK','41':'OR','42':'PA','44':'RI','45':'SC','46':'SD','47':'TN','48':'TX','49':'UT','50':'VT','51':'VA','53':'WA','54':'WV','55':'WI','56':'WY'};
const P=d3.geoAlbersUsa().scale(1300).translate([487.5,305]);
const fc=topo.feature(us,us.objects.counties).features,M={};
for(const f of fc){const s=FIPS[f.id.slice(0,2)];if(s){const k=f.properties.name.toLowerCase().replace(/[.']/g,'')+'|'+s;(M[k]=M[k]||[]).push(f)}}
const pts=JSON.parse(fs.readFileSync(__dirname+'/pts.json')),out={},no=[];
for(const[g,s,k,ll]of pts){let c=ll?[ll[1],ll[0]]:null;
 if(!c){let n=g.toLowerCase().replace(/[.']/g,'').replace(/ county$/,'').replace(/ parish$/,'').replace(/^memphis and /,'');const f=M[n+'|'+s];if(f){c=d3.geoCentroid(f[0])}else{no.push(g+'|'+s);continue}}
 const q=P(c);if(q)out[g+'|'+s]=q.map(v=>Math.round(v*10)/10)}
fs.writeFileSync(__dirname+'/xy.json',JSON.stringify(out));console.log('projected',Object.keys(out).length,'missing',no.join('; '));
