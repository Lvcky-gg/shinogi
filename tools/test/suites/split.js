/* the stories come in small files (data/st/); every card must read exactly as it would from data/stories.json */
__run(async()=>{const bad=[],n={smith:0,school:0,pair:0,sword:0},big=()=>__GOT.includes('stories'),no=w=>{if(big()){bad.push(w+' loaded the big file');__GOT.length=0}};
  await fitData();await worksData();
  for(const v of ['home','kantei','kata','smiths','lineage','library','reference','fittings','market']){location.hash=v;await __W(900);no(v)}
  if(!SD||!SD.have.size)bad.push('the leading smith’s stories should be ready for printing');
  for(const h of ['smith/yoshimitsu','school/rai','compare/masamune/sadamune/go','versus/tegai/hosho/senjuin','feature/h_notare','province/Higo','sword/'+encodeURIComponent(NAMED[0].jp)]){location.hash=h;await __W(900);no(h);if($('#dlg .skel'))bad.push(h+' is still waiting')}
  $('#dlg').close();
  /* a small file that will not load: the card still gets its story, from the big one */
  const F=fillPK(JSON.parse(JSON.stringify(__D.stories))),parts=SCHOOLS.map(s=>s.id);
  await storyFor(parts);if(STORYD)bad.push('a school file failed to load');
  const same=(w,f)=>{const a=f(SD),b=f(F);if(a!==b){let i=0;while(a[i]===b[i])i++;bad.push(`${w} differs: …${a.slice(i-20,i+50)} / …${b.slice(i-20,i+50)}`)}};
  for(const s of S){n.smith++;same('smith/'+s.id,D=>storyHTML(D,'smith',s.id));if(hasStory(s.id)!==!!(F.smith[s.id]&&F.smith[s.id].p.length))bad.push('hasStory '+s.id)}
  for(const s of SCHOOLS){n.school++;same('school/'+s.id,D=>storyHTML(D,'school',s.id))}
  for(const x of F.apart){n.pair++;same('pair '+x.a+'/'+x.b,D=>x.k==='smith'?srcCompare(D,[x.a,x.b],[BY[x.a].sid,BY[x.b].sid]):srcCompare(D,[],[x.a,x.b]))}
  F.named.forEach((x,i)=>{n.sword++;const y={...SD.named[i]};delete y.i;const k=o=>JSON.stringify(Object.entries(o).sort());if(k(x)!==k(y))bad.push('sword '+x.jp);for(const s of JSON.stringify(x).match(/\[\[[^\]]+\]\]/g)||[])for(const c of s.slice(2,-2).split(','))if(!SD.src[c.trim()])bad.push('sword '+x.jp+' lost source '+c)});
  if(JSON.stringify(SD.feat)!==JSON.stringify(F.feat)||JSON.stringify(SD.dozen)!==JSON.stringify(F.dozen))bad.push('feature lists or counted-as-one groups differ');
  no('comparing');
  /* search: names at once from the small files, the story text only from the third letter */
  {const ty=async v=>{const i=$('#qji');i.value=v;i.dispatchEvent(new Event('input'));await __W(60)};
   location.hash='home';await __W(500);quickJump();await __W(400);no('opening the search');await ty('ma');no('two letters');if(!$('#qjr [data-qs]'))bad.push('two letters should find smiths');
   await ty('hideyoshi');await __until(()=>$('#qjr [data-qp]'));if(!big()||!$('#qjr [data-qp]'))bad.push('the third letter should bring in the stories');if(/Looking through/.test($('#qjr').textContent))bad.push('the waiting line should go');
   /* with the file out of reach the search still works, says so, and does not keep asking */
   $('#dlg').close();STORYD=null;STORY=null;__GOT.length=0;window.__DOWN=/^stories$/;quickJump();await __W(300);await ty('masamune');await __W(300);if(!$('#qjr [data-qs]')||!/could not be loaded/.test($('#qjr').textContent))bad.push('a failed story search should say so and keep the names');
   if(__GOT.filter(x=>x==='stories').length>1)bad.push('a failed story search should not repeat itself');$('#dlg').close();STORYD=null;STORY=null;__GOT.length=0;window.__DOWN=null}
  delete PART.rai;SD.have.delete('rai');window.__DOWN=/^st\//;const D=await storyFor(['rai']);if(!big()||D!==STORYD||!D.smith.kunitoshi_rai)bad.push('the big file should step in when a small one fails');
  __report({ok:!bad.length,detail:Object.entries(n).map(([k,v])=>v+' '+k).join(', ')+(bad.length?` · ${bad.length} differ`:' · all identical, big file never loaded'),problems:bad.slice(0,20)});
});
