// Shortens a tool's code before plain.mjs. Use it when a page gets close to 65,000 bytes: app(..., mini=True).
import {minify} from 'terser';import fs from 'fs';
const r=await minify(fs.readFileSync(process.argv[2],'utf8'),{toplevel:true,ecma:2017,compress:{toplevel:true,passes:3,unsafe_arrows:true},mangle:{toplevel:true},parse:{bare_returns:true},format:{comments:false}});
fs.writeFileSync(process.argv[3],r.code);
