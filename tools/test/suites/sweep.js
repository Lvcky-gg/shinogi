/* every card renders without "undefined", "NaN", "[object" or "null" in its text, and without page errors */
__run(async()=>{const bad=[],n={};
  const chk=k=>{n[k.split('/')[0]]=(n[k.split('/')[0]]||0)+1;const t=$('#dlg').innerText,m=t.match(/.{0,30}(undefined|NaN|\[object|\bnull\b).{0,20}/);if(m)bad.push(k+': '+m[0]);const ids=new Set();for(const e of document.querySelectorAll('[id]')){if(ids.has(e.id)&&!dupSeen.has(e.id)){dupSeen.add(e.id);bad.push(k+': duplicate id #'+e.id)}ids.add(e.id)}};const dupSeen=new Set();
  for(const s of S){if(!__mine())continue;showSmith(s,true);chk('smith/'+s.id)}
  for(const s of SCHOOLS){if(!__mine())continue;showSchool(s,true);chk('school/'+s.id)}
  for(const c of Object.keys(FEAT)){if(!__mine())continue;showFeature(c,true);chk('feature/'+c)}
  for(const p of (REF.provinces||[]).map(r=>r[0])){if(!__mine())continue;showProvince(p,true);chk('province/'+p)}
  const D=await storyData();NAMED=D.named;await worksData();
  for(const s of S){if(!__mine())continue;showSmith(s,true);await __W(2);chk('story/'+s.id)}
  for(const x of NAMED){if(!__mine())continue;if(!showSword(x.jp,true))bad.push('sword card missing: '+x.jp);await __W(5);chk('sword/'+x.jp)}
  await fitData();for(const f of FIT.schools){if(!__mine())continue;showFitting(f.id,true);chk('fitting/'+f.id)}
  for(let i=0;i<40;i++){if(!__mine())continue;const a=S[i*7%S.length],b=S[(i*13+5)%S.length],c=S[(i*29+11)%S.length],d=S[(i*31+3)%S.length];showCompare(a,b,true);chk('compare/2');showCompare(a,b,true,[c,d]);chk('compare/4')}
  /* every cited school pair, and a run of threes and fours */
  for(const x of D.apart.filter(x=>x.k==='school')){if(!__mine())continue;showVersus([SCH[x.a],SCH[x.b]],true);await __W(2);chk('versus/2');if(!$('#cmpb .apart sup.cite'))bad.push('no cited note: versus/'+x.a+'/'+x.b)}
  for(let i=0;i<SCHOOLS.length;i++){if(!__mine())continue;const q=k=>SCHOOLS[(i*k+k)%SCHOOLS.length];showVersus([SCHOOLS[i],q(7),q(11)],true);chk('versus/3');showVersus([SCHOOLS[i],q(7),q(11),q(17)],true);chk('versus/4')}
  for(const v of VIEWS){showView(v);await __W(30)}
  __report({ok:!bad.length,n,detail:Object.entries(n).map(([k,v])=>v+' '+k).join(', ')+(bad.length?` · ${bad.length} bad`:' · all clean'),problems:bad.slice(0,40)});
});
