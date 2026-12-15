/* what you load into Kantei is what you get: smiths, schools, study presets and the five typical blades */
__run(async()=>{const bad=[],lead=()=>last[0]?.s,click=(a,v)=>{const b=document.createElement('button');b.dataset[a]=v;document.body.append(b);b.click();b.remove()};
  let n=0,tied=0;
  for(const s of S){loadProfile(s.f,s.per,yr(s),{id:s.id});n++;
    if(lead()?.id!==s.id)bad.push(`${s.id} loads as ${lead()?.id}`);
    if($('#cands .cand button')?.dataset.id!==s.id)bad.push(`${s.id}: the list starts with another smith`);
    if(!$('#hcall').textContent.includes(s.name))bad.push(`${s.id}: the stage names another smith`);
    if(sel.has('s_uchizori')&&(bladeType()!=='t_tanto'||/check the measurements/.test($('#verdict').textContent)))bad.push(`${s.id}: uchizori, but shown as a long sword`);
    const pc=periodChip(s.per,yr(s)),odd=[...sel].filter(c=>c!==pc&&!(s.f[c]>0));if(odd.length)bad.push(`${s.id}: picks not on record: ${odd}`);
    for(const g of EXCL)if([...sel].filter(c=>FEAT[c].g===g).length>1)bad.push(`${s.id}: two picks in ${g}`);
    if(last.slice(1).some(x=>Math.round(x.sc*100)>=Math.round(last[0].sc*100))){tied++;if(!/at least as well/.test($('#verdict').textContent))bad.push(`${s.id}: does not say that others fit as well`)}}
  for(const c of SCHOOLS){loadProfile(c.fm,c.pers,yr(c),{sid:c.id});if(lead()?.sid!==c.id)bad.push(`school ${c.id} loads as ${lead()?.id}`)}
  /* through the real button, then undo, a shared link, a saved session and a changed pick */
  const a=S.find(s=>!Object.keys(s.own).length),b=BY.kiyomaro;
  click('load',a.id);if(lead().id!==a.id)bad.push('the card button loads someone else');
  const link=kLink();$('#preset').value='0';$('#preset').dispatchEvent(new Event('change'));$('#toastu').click();if(lead().id!==a.id)bad.push('undo loses the loaded smith');
  click('load',b.id);kOpen(link.split('?')[1]);if(lead().id!==a.id)bad.push('a shared link loses the loaded smith');
  loaded=null;loaded=store.get('shinogi.loaded',null);update();if(lead().id!==a.id)bad.push('a saved session loses the loaded smith');
  toggleFeat([...sel][0]);update();if(isLoaded(a))bad.push('the lead does not lapse when a pick changes');
  const want=[x=>x.den==='Soshu',x=>/ichimonji/i.test(x.name+x.school),x=>x.sid==='hosho',x=>x.id==='kanemoto',x=>x.sid==='awataguchi',x=>x.id==='hiromitsu',x=>x.id==='sukehiro',x=>x.sid==='hizen',x=>/aoe$/.test(x.sid),x=>x.id==='kiyomaro',x=>x.id==='kotetsu',x=>x.id==='muramasa'];
  if(want.length!==PRESETS.length)bad.push('a preset has no check here');
  PRESETS.forEach((p,i)=>{$('#preset').value=i;$('#preset').dispatchEvent(new Event('change'));const u=p[1].filter(c=>!FEAT[c]);if(u.length)bad.push(`${p[0]}: unknown ${u}`);if(!want[i]?.(lead()))bad.push(`preset “${p[0]}” leads with ${lead().id}`)});
  for(const d of HDEN){click('htry',d.k);if(lead().den!==d.k)bad.push(`${d.k}-den blade leads with ${lead().id}`)}
  __report({ok:!bad.length,detail:`${n} smiths, ${SCHOOLS.length} schools, ${PRESETS.length} presets and ${HDEN.length} typical blades load as themselves · ${tied} smiths say that others fit as well`,problems:bad.slice(0,25)})});
