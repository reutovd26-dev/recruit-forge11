const {chromium}=require('../tests/node_modules/playwright');const path=require('path');const fs=require('fs');
(async()=>{const b=await chromium.launch({headless:true,args:['--no-sandbox']});const p=await b.newPage();p.on('pageerror',e=>console.error('PAGEERROR',e.stack));await p.goto('file://'+path.resolve('work/app.html'));
const out=await p.evaluate(()=>{
 const F=presetPack(), norm=s=>String(s||'').toLowerCase();
 const objMap=new Map(), kwMap=new Map(), dollMap=new Map();
 for(const [k,d] of Object.entries(F.statDefs))if(!pack.statDefs[k])pack.statDefs[k]=Core.clone(d);
 pack.sheetLayout.statOrder=Core.orderKeys(Object.keys(pack.statDefs),pack.sheetLayout.statOrder);
 const takenKw=new Set(pack.keywords.flatMap(k=>[norm(k.name),...(k.aliases||[]).map(norm)]));
 for(const k of F.keywords){const old=pack.keywords.find(x=>norm(x.name)===norm(k.name));if(old){kwMap.set(k.id,old.id);continue;}const c=Core.clone(k);c.aliases=(c.aliases||[]).filter(a=>!takenKw.has(norm(a)));if(pack.keywords.some(x=>x.id===c.id))c.id='factory-'+c.id;pack.keywords.push(c);kwMap.set(k.id,c.id);takenKw.add(norm(c.name));c.aliases.forEach(a=>takenKw.add(norm(a)));}
 const activeByKey=new Map(alive().map(o=>[o.type+'|'+norm(o.name),o.id]));const usedIds=new Set(pack.objects.map(o=>o.id));
 for(const o of F.objects){const key=o.type+'|'+norm(o.name);if(activeByKey.has(key)){objMap.set(o.id,activeByKey.get(key));continue;}const c=Core.clone(o);if(usedIds.has(c.id))c.id='factory-'+c.id;usedIds.add(c.id);pack.objects.push(c);objMap.set(o.id,c.id);}
 const remapObj=o=>{for(const k of ['abilities','grantAbilities'])if(Array.isArray(o[k]))o[k]=o[k].map(id=>objMap.get(id)||id);if(o.variantOf)o.variantOf=objMap.get(o.variantOf)||o.variantOf;for(const g of o.grantsSlots||[])g.accepts=(g.accepts||[]).map(a=>a.startsWith('id:')?'id:'+(objMap.get(a.slice(3))||a.slice(3)):a);};
 pack.objects.forEach(remapObj);
 for(const d of F.dolls){const c=Core.clone(d);if(pack.dolls.some(x=>x.id===c.id))c.id='factory-'+c.id;if(c.suitId)c.suitId=objMap.get(c.suitId)||c.suitId;pack.dolls.push(c);dollMap.set(d.id,c.id);}
 const remapChar=c=>{c.profileId=objMap.get(c.profileId)||c.profileId;for(const d of c.dolls||[]){d.dollId=dollMap.get(d.dollId)||d.dollId;const fix=n=>{if(n.item)n.item.itemId=objMap.get(n.item.itemId)||n.item.itemId;(n.children||[]).forEach(fix);};(d.slots||[]).forEach(fix);for(const t of d.traits||[])if(t.kind==='ability')t.id=objMap.get(t.id)||t.id;}return c;};
 for(const c of F.characters){const n=remapChar(Core.clone(c));if(pack.characters.some(x=>x.id===n.id))n.id='factory-'+n.id;pack.characters.push(n);}
 pack.roster.charIds=[...new Set([...pack.roster.charIds,...F.roster.charIds])];pack.savedViews=[...(pack.savedViews||[]),...(F.savedViews||[])];
 addComplexTemplates(pack);pack.name='40k-mod · Проверенная сборка + QA';pack.roster.limits.points=Math.max(pack.roster.limits.points||0,Core.rosterInfo(pack).total+100);pack.roster.limits.maxChars=Math.max(pack.roster.limits.maxChars||0,pack.roster.charIds.length+2);
 const tests=runTests();return {pack,tests:{pass:tests.pass,total:tests.total,fails:tests.rows.filter(r=>!r.ok)},counts:{objects:pack.objects.length,alive:alive().length,characters:pack.characters.length,dolls:pack.dolls.length,keywords:pack.keywords.length},warnings:pack.characters.map(c=>({name:c.name,warnings:Core.computeCharacter(pack,c).warnings}))};
});
fs.writeFileSync('work/final-pack.json',JSON.stringify(out.pack,null,2));fs.writeFileSync('work/merge-result.json',JSON.stringify({...out,pack:undefined},null,2));console.log(JSON.stringify({...out,pack:undefined},null,2));await b.close();})().catch(e=>{console.error(e);process.exit(1)});
