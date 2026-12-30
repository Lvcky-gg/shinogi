/* every internal link in every card points at something that exists */
__run(async()=>{const bad=[],cnt={};
  await storyData().then(D=>{if(D&&D.named&&!NAMED)NAMED=D.named});await worksData();await fitData();
  const PROVS=new Set([...(REF.provinces||[]).map(r=>r[0]),...S.flatMap(s=>provOf(s))]),c=k=>cnt[k]=(cnt[k]||0)+1;
  const check=where=>{const b=$('#dlg');
    b.querySelectorAll('[data-sid]').forEach(e=>{c('smith');if(!BY[e.dataset.sid])bad.push(where+' → smith '+e.dataset.sid)});
    b.querySelectorAll('[data-school]').forEach(e=>{c('school');if(!SCH[e.dataset.school])bad.push(where+' → school '+e.dataset.school)});
    b.querySelectorAll('[data-feat]').forEach(e=>{c('feature');if(!FEAT[e.dataset.feat])bad.push(where+' → feature '+e.dataset.feat)});
    b.querySelectorAll('[data-sword]').forEach(e=>{c('sword');if(!(NAMED||[]).some(x=>x.jp===e.dataset.sword))bad.push(where+' → sword '+e.dataset.sword)});
    b.querySelectorAll('[data-fit]').forEach(e=>{c('fitting');if(!FIT.schools.some(x=>x.id===e.dataset.fit))bad.push(where+' → fitting '+e.dataset.fit)});
    b.querySelectorAll('[data-prov]').forEach(e=>{c('province');if(!PROVS.has(e.dataset.prov))bad.push(where+' → province '+e.dataset.prov)});
    b.querySelectorAll('[data-cite]').forEach(e=>{c('citation');if(!b.querySelector('#cite-'+e.dataset.cite))bad.push(where+' → citation '+e.dataset.cite)});
    b.querySelectorAll('[data-cites]').forEach(e=>e.dataset.cites.split(',').forEach(n=>{c('citation');if(!b.querySelector('#cite-'+n))bad.push(where+' → citation '+n)}));
    b.querySelectorAll('[data-fsrc]').forEach(e=>{c('citation');if(!document.getElementById('fdsrc-'+e.dataset.fsrc))bad.push(where+' → source '+e.dataset.fsrc)});
    b.querySelectorAll('a.xl').forEach(()=>c('in-text'));
    b.querySelectorAll('a[href^="#"]').forEach(e=>{const t=e.getAttribute('href');if(t!=='#'&&!/^#(kantei|smiths|lineage|fittings|kata|reference|library|market)$/.test(t)&&!/^#(smith|school|feature|province|fitting|sword|compare)\//.test(t))bad.push(where+' → href '+t)})};
  for(const s of S){if(!__mine())continue;showSmith(s,true);await __W(5);check('smith/'+s.id)}
  for(const s of SCHOOLS){if(!__mine())continue;showSchool(s,true);await __W(5);check('school/'+s.id)}
  for(const k of Object.keys(FEAT)){if(!__mine())continue;showFeature(k,true);await __W(5);check('feature/'+k)}
  for(const p of PROVS){if(!__mine())continue;if(showProvince(p,true))check('province/'+p);else bad.push('province card fails: '+p)}
  for(const f of FIT.schools){if(!__mine())continue;showFitting(f.id,true);check('fitting/'+f.id)}
  for(const x of NAMED){if(!__mine())continue;if(showSword(x.jp,true)){await __W(20);check('sword/'+x.jp)}else bad.push('sword card fails: '+x.jp)}
  __report({ok:!bad.length,n:cnt,detail:Object.entries(cnt).map(([k,v])=>v+' '+k).join(', ')+(bad.length?` · ${bad.length} broken`:' · none broken'),problems:[...new Set(bad)].slice(0,40)});
});
