from pathlib import Path
p=Path('work/app.html');s=p.read_text()
def rep(a,b,count=1):
 global s
 assert a in s, a[:100]
 s=s.replace(a,b,count)
# CSS: visible scrollbars, real list height, sticky install footer
rep('.catalog-view-row button{align-self:end}\n</style>', '''.catalog-view-row button{align-self:end}
/* v9.2: скролл всегда доступен; список выбора не прячется в свёрнутых категориях */
.win-body,.picker-list,.picker-preview,.palette-list,#gs-res{scrollbar-width:thin;scrollbar-color:var(--acc) var(--s2);overscroll-behavior:contain}
.win-body::-webkit-scrollbar,.picker-list::-webkit-scrollbar,.picker-preview::-webkit-scrollbar,.palette-list::-webkit-scrollbar,#gs-res::-webkit-scrollbar{width:12px;height:12px}
.win-body::-webkit-scrollbar-track,.picker-list::-webkit-scrollbar-track,.picker-preview::-webkit-scrollbar-track,.palette-list::-webkit-scrollbar-track,#gs-res::-webkit-scrollbar-track{background:var(--s2);border-radius:6px}
.win-body::-webkit-scrollbar-thumb,.picker-list::-webkit-scrollbar-thumb,.picker-preview::-webkit-scrollbar-thumb,.palette-list::-webkit-scrollbar-thumb,#gs-res::-webkit-scrollbar-thumb{background:var(--acc);border:2px solid var(--s2);border-radius:6px;min-height:36px}
.picker-list{height:min(58vh,620px);max-height:none;overflow-y:scroll;flex:none}
.picker-preview{height:min(58vh,620px);max-height:none;overflow-y:scroll}
.picker-install{position:sticky;bottom:0;z-index:2;background:var(--s1);padding:8px 0;margin-top:8px;border-top:1px solid var(--bd);display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.picker-install button{padding:7px 14px;font-size:13px}
@media(max-width:760px){.picker-list{height:32vh}.picker-preview{height:32vh}.win{max-height:calc(100dvh - 16px)}}
</style>''')
# group default open support
rep("function groupAttrs(scope,name,forceOpen=false){\n  const open=forceOpen||groupOpen[groupKey(scope,name)]===true;", "function groupAttrs(scope,name,forceOpen=false,defaultOpen=false){\n  const saved=groupOpen[groupKey(scope,name)];\n  const open=forceOpen||(typeof saved==='boolean'?saved:defaultOpen);")
# picker: separate footer + default-open groups
rep('<div class="picker-list" id="pick-list"></div><div class="picker-preview" id="pick-preview"></div></div>`,{width:980});', '<div class="picker-list" id="pick-list" tabindex="0" aria-label="Доступные предметы"></div><div class="picker-preview" id="pick-preview"></div></div><div class="picker-install"><button class="pri" id="pick-equip" disabled>Выберите предмет</button><span class="mut" id="pick-action-hint">Список прокручивается колесом, полосой справа или клавишами PageDown / End.</span></div>`,{width:980});')
rep("<div class=\"warnbox\">${esc(v.why)}</div>`}<div class=\"picker-install\"><button class=\"pri sm\" id=\"pick-equip\" ${v.ok?'':'disabled'}>${replace?'Заменить предмет':'Установить предмет'}</button></div>`;\n    q('#pick-equip').onclick=()=>doPick(selected);", "<div class=\"warnbox\">${esc(v.why)}</div>`}`;\n    const btn=q('#pick-equip');btn.disabled=!v.ok;btn.textContent=replace?'Заменить предмет':'Установить предмет';btn.onclick=()=>doPick(selected);")
rep("if(!selected&&visible.length)selected=visible[0].o.id;\n    q('#pick-list').innerHTML", "if(!selected&&visible.length)selected=visible[0].o.id;\n    if(!visible.length){const btn=q('#pick-equip');btn.disabled=true;btn.textContent='Нет совместимого предмета';}\n    q('#pick-list').innerHTML")
rep("catalogGroups(visible.map(x=>x.o),p).map(([name,items])=>`<details class=\"catalog-group\" ${groupAttrs('catalog',name,!!String(p.q||'').trim())}>", "catalogGroups(visible.map(x=>x.o),p).map(([name,items])=>`<details class=\"catalog-group\" ${groupAttrs('slot-catalog',name,!!String(p.q||'').trim(),true)}>")
# dice improve/worsen
rep("else if (m.op === 'improve') value = diceMath(value, typeof v==='number'?dir*Math.abs(v):v, '+');\n        else if (m.op === 'worsen') value = diceMath(value, typeof v==='number'?dir*Math.abs(v):v, '-');", "else if (m.op === 'improve' || m.op === 'worsen') {\n          const sign=(m.op==='improve'?dir:-dir);\n          const delta=typeof v==='number'?sign*Math.abs(v):diceMath(v,sign,'*');\n          value = diceMath(value, delta, '+');\n        }")
# suit profile mods + roll scope
rep("if(sc==='zone:suit')return !!suit && m.dollIdx===suit.dollIdx && (m.zonePath===suit.path || String(m.zonePath||'').startsWith(suit.path+'.'));", "if(sc==='zone:suit')return !!suit && m.dollIdx===suit.dollIdx && (m.zonePath===suit.path || String(m.zonePath||'').startsWith(suit.path+'.'));")
rep("if(sc!=='profile' && !(target==='stat:AR_ZONE' || target.startsWith('stat:AR_'))) return false;\n      return scopeMatches(m,'',-1,false);", "const weaponOnly=['stat:A','stat:AP','stat:D','stat:S','stat:range','weapon:skill'].includes(target);\n      if(sc==='zone:suit') return !weaponOnly && scopeMatches(m,'',-1,false);\n      if(sc!=='profile' && !(target==='stat:AR_ZONE' || target.startsWith('stat:AR_'))) return false;\n      return scopeMatches(m,'',-1,false);")
rep("const mods = allMods.filter(m => m.target === 'roll:' + rk).map(m => ({ ...m }));", "const mods = allMods.filter(m => m.target === 'roll:' + rk && ((m.scope||'profile')==='profile' || ((m.scope||'profile')==='zone:suit' && scopeMatches(m,'',-1,false)))).map(m => ({ ...m }));")
# range calculation
rep("const ownerS = stats.S ?? parseValue(pack.statDefs.S?.min??1);\n        for (const f of ['A', 'S', 'AP', 'D'])", "const ownerS = stats.S ?? parseValue(pack.statDefs.S?.min??1);\n        const rangeMods=allMods.filter(m=>m.target==='stat:range'&&(!m.modeName||m.modeName===modeName)&&scopeMatches(m,w.path,w.dollIdx,melee));\n        const rangeResult=applyMods(parseValue(mode.range??w.obj.range??0),rangeMods.map(m=>({...m})),{direction:'higherBetter',min:0},ctx,warnings);\n        for (const f of ['A', 'S', 'AP', 'D'])")
rep("return { name: modeName, range: mode.range ?? w.obj.range ?? '—', type:", "return { name: modeName, range: rangeResult.value, rangeTrace: rangeResult.trace, type:")
# range trace UI
rep("else { cls=c==='range'?'num':''; inner=esc(c==='range'?Core.valueText(md.range):(md.type||'—')); }", "else if(c==='range'){cls='num';inner=`<button class=\"kw mono\" data-wtrace=\"${w.dollIdx}|${esc(w.path)}|${esc(md.name)}|range\" title=\"Трассировка дальности\">${esc(Core.valueText(md.range))}</button>`;} else { inner=esc(md.type||'—'); }")
rep("const val=f==='skill'?md.skill.mod:md.stats[f].value; const trace=f==='skill'?md.skill.trace:md.stats[f].trace;", "const val=f==='skill'?md.skill.mod:f==='range'?md.range:md.stats[f].value; const trace=f==='skill'?md.skill.trace:f==='range'?md.rangeTrace:md.stats[f].trace;")
rep("(f==='skill'?'Hit':f),trace", "(f==='skill'?'Hit':f==='range'?'Дальность':f),trace")
# preview signature includes range
rep("const sig = x => ['A','S','AP','D'].map(f => Core.valueText(x.stats[f].value)).join('/') + '|' + x.skill.modText;", "const sig = x => ['A','S','AP','D'].map(f => Core.valueText(x.stats[f].value)).join('/') + '|' + x.skill.modText + '|' + Core.valueText(x.range);")
rep("wlines.push(`<div>${esc(w.obj.name)} · ${esc(md.name)}: A", "wlines.push(`<div>${esc(w.obj.name)} · ${esc(md.name)}: дальн. ${esc(Core.valueText(md.range))}, A")
# mod targets + modeName field
rep("'stat:A', 'stat:AP', 'stat:D', 'stat:S', 'stat:range'].filter", "'stat:A', 'stat:AP', 'stat:D', 'stat:S', 'stat:range', 'roll:hit', 'roll:wound', 'roll:save'].filter")
rep("${field('Приоритет',`<input class=\"m-prio\" type=\"number\" value=\"${m.priority || 0}\" title=\"приоритет SET\">`)}", "${field('Приоритет',`<input class=\"m-prio\" type=\"number\" value=\"${m.priority || 0}\" title=\"приоритет SET\">`)}\n    ${field('Режим оружия',`<input class=\"m-mode\" value=\"${esc(m.modeName || '')}\" placeholder=\"пусто = все режимы\">`)}")
rep("priority: +r.querySelector('.m-prio').value || 0 };", "priority: +r.querySelector('.m-prio').value || 0, ...(r.querySelector('.m-mode')?.value.trim()?{modeName:r.querySelector('.m-mode').value.trim()}: {}) };")
# validate mods in editors
rep("const readMods=()=>{o.mods=$$('.modrow[data-mi]').map(readModRowEl);};", "const readMods=()=>{o.mods=$$('.modrow[data-mi]').map(readModRowEl);for(const m of o.mods){const err=Core.validateMod(m,pack.statDefs);if(err){toast(err,true);return false;}}return true;};")
rep("const readAll=(requireMode=true)=>{readMods();readAbilities();", "const readAll=(requireMode=true)=>{if(readMods()===false)return false;readAbilities();")
rep("const readGrants = () => { k.grants = [...root.querySelectorAll('#kg-list .modrow[data-mi]')].map(readModRowEl); };", "const readGrants = () => { k.grants = [...root.querySelectorAll('#kg-list .modrow[data-mi]')].map(readModRowEl); for(const m of k.grants){const err=Core.validateMod(m,pack.statDefs);if(err){toast(err,true);return false;}} return true; };")
rep("readGrants();\n      commit('Кейворд '", "if(readGrants()===false)return;\n      commit('Кейворд '")
# export validateMod
rep("validatePack, normalizeChar, evalExpr,", "validatePack, validateMod, normalizeChar, evalExpr,")
# insert validateMod before validatePack
rep("function validatePack(pack) {", """function validateMod(m, statDefs={}) {
  if(!m||typeof m!=='object')return 'Модификатор должен быть объектом';
  const targets=new Set([...Object.keys(statDefs).map(k=>'stat:'+k),'stat:AR_ZONE','stat:A','stat:S','stat:AP','stat:D','stat:range','weapon:skill','roll:hit','roll:wound','roll:save']);
  if(!targets.has(m.target))return 'Неизвестная цель модификатора: '+m.target;
  if(!['set','add','mul','improve','worsen'].includes(m.op))return 'Неизвестная операция: '+m.op;
  if(!['stack','unique','highest'].includes(m.stack||'stack'))return 'Неизвестная стек-политика: '+m.stack;
  if(m.priority!=null&&!Number.isFinite(+m.priority))return 'Приоритет должен быть числом';
  const raw=String(m.value??'').trim();if(!raw)return 'У модификатора «'+m.target+'» пустое значение';
  const numeric=/^[+-]?\\d+(?:\\.\\d+)?$/.test(raw)||looksLikeDiceInput(raw);
  if(numeric){const v=validateValueInput(raw,false);if(!v.ok)return m.target+': '+v.error;}
  else {try{evalExpr(raw,{stats:new Proxy({},{has:()=>true,get:()=>1}),keywords:new Set(),slots:new Proxy({},{has:()=>true,get:()=>true})});}catch(e){return m.target+': '+e.message;}}
  if(m.cond){try{evalExpr(m.cond,{stats:new Proxy({},{has:()=>true,get:()=>1}),keywords:new Set(),slots:new Proxy({},{has:()=>true,get:()=>true})});}catch(e){return 'Условие «'+m.target+'»: '+e.message;}}
  return '';
}
function validatePack(pack) {""")
# structural validation: duplicate ids + mod fields
rep("const objects=checkArr(pack.objects,'objects');", "const objects=checkArr(pack.objects,'objects');\n  const ids=new Set();for(const o of objects){if(isObj(o)&&typeof o.id==='string'){if(ids.has(o.id))errors.push('Повторяющийся id объекта: '+o.id);ids.add(o.id);}}")
rep("for(const k of ['mods','keywords','grantsSlots','modes'])for(const [j,v] of (o[k]||[]).entries())if(!isObj(v))errors.push('objects['+i+'].'+k+'['+j+'] должен быть объектом');", "for(const k of ['mods','keywords','grantsSlots','modes'])for(const [j,v] of (o[k]||[]).entries())if(!isObj(v))errors.push('objects['+i+'].'+k+'['+j+'] должен быть объектом');\n    for(const [j,m] of (o.mods||[]).entries())if(isObj(m)){if(typeof m.target!=='string'||!m.target)errors.push('objects['+i+'].mods['+j+']: нужна цель');if(m.op!=null&&!['set','add','mul','improve','worsen'].includes(m.op))errors.push('objects['+i+'].mods['+j+']: неизвестная операция');}")
# roll caps settings
rep("<label class=\"mut\">Глубина кукол</label><input id=\"s-depth\" type=\"number\" style=\"width:60px\" value=\"${pack.rules.maxDepth}\"></div></div>", "<label class=\"mut\">Глубина кукол</label><input id=\"s-depth\" type=\"number\" style=\"width:60px\" value=\"${pack.rules.maxDepth}\"></div><div class=\"frow\"><label class=\"mut\">Кап броска попадания</label><input id=\"cap-hit\" type=\"number\" min=\"0\" max=\"6\" style=\"width:60px\" value=\"${pack.rules.rollCaps.hit}\"><label class=\"mut\">Кап раны</label><input id=\"cap-wound\" type=\"number\" min=\"0\" max=\"6\" style=\"width:60px\" value=\"${pack.rules.rollCaps.wound}\"><label class=\"mut\">Кап спасброска</label><input id=\"cap-save\" type=\"number\" min=\"0\" max=\"6\" style=\"width:60px\" value=\"${pack.rules.rollCaps.save}\"></div></div>")
rep("$('#hit-edit').onclick = hitRulesForm;", "for(const rk of ['hit','wound','save'])$('#cap-'+rk).onchange=e=>commit('Кап броска '+rk,()=>pack.rules.rollCaps[rk]=Math.max(0,Math.min(6,Math.round(+e.target.value||0))));\n  $('#hit-edit').onclick = hitRulesForm;")
p.write_text(s)
print('patched',len(s))
