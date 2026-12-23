// node hbtest.js <slug...> : controleert pagina's, maakt de algemene PDF en telt of elke sectie op één vel past
const {chromium}=require('playwright');const fs=require('fs');const R=require('path').resolve(__dirname,'..')+'/';const CODE=require('crypto').createHash('sha256').update(JSON.parse(fs.readFileSync(R+'tools/slot.json')).sleutel+'pdf').digest('hex').slice(0,10);
(async()=>{const b=await chromium.launch();fs.mkdirSync(R+'brochures/handboek',{recursive:true});
for(const s of process.argv.slice(2)){const c=await b.newContext({viewport:{width:1280,height:900}});const p=await c.newPage();const err=[];p.on('pageerror',x=>err.push(x.message));
await p.goto('http://localhost:8765/brochure-'+s+'-embed.html',{waitUntil:'networkidle'});
await p.fill('#sv-ww',process.env.HB_WW||'');await p.click('#sv-poort-f button');await p.waitForSelector('#sv-teller');
const n=await p.locator('.sv-cover,.sv-blad').count();
await c.addInitScript(()=>{window.print=()=>{window.__gedrukt=true}});const [w]=await Promise.all([p.waitForEvent('popup'),p.click('#sv-print')]);await w.waitForLoadState('networkidle');await w.evaluate(()=>document.fonts.ready);await w.waitForFunction(()=>window.__gedrukt,null,{timeout:8000}).catch(()=>{});

const hoog=await w.evaluate(()=>[...document.querySelectorAll('.sv-cover,.sv-blad')].map(x=>Math.round(x.getBoundingClientRect().height*(+x.style.zoom||1)*25.4/96)+(x.style.zoom?'z'+x.style.zoom:x.classList.contains('hb-breed')?'b':'')));
const f=R+'brochures/handboek/nvhp-'+s+'-2027-'+CODE+'.pdf';await w.pdf({path:f,preferCSSPageSize:true,printBackground:true,tagged:true,outline:false});
console.log(s,'secties',n,'hoogtes mm',hoog.join(' '),'max 270.5','fouten',err.join('|')||'geen',(fs.statSync(f).size/1024|0)+' kB');await c.close()}
await b.close()})();
