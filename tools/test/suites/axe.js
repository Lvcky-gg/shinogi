/* axe-core on every view and a few open cards, including the photo viewer. "skip-link" is ignored: the view
   links (#kantei, #kata…) are router links, not skip links. */
__run(async()=>{const out=[];let n=0;const want=innerWidth;const scan=async w=>{if(!__mine())return;n++;/* measure the settled page: headless frames can leave a fade half done */document.getAnimations().forEach(x=>{try{x.finish()}catch{}});await __W(30);const r=await axe.run(document,{resultTypes:['violations']});r.violations.filter(x=>x.id!=='skip-link').forEach(x=>out.push(`${w}: ${x.id} (${x.impact}) ×${x.nodes.length} ${x.nodes.slice(0,2).map(n=>n.target.join(' ')).join(' ; ')}`))};
  viewSet('scheme','dark');
  for(const v of ['home','kantei','smiths','lineage','fittings','kata','reference','library','market']){location.hash=v;await __W(1500);await scan(v)}
  location.hash='kata';await __W(800);for(const k of ['daily','quiz','review','vote']){kataTab(k);await __W(300);await scan('kata '+k)}
  for(const q of Object.keys(KQ)){kataTab('quiz',q);await __W(150);await scan('kata quiz '+q);document.querySelector('#'+q+' .mq .btn')?.click();await __W(150);await scan('kata quiz answered '+q)}
  kataTab('vote');kchoice='on';newQ();await __W(200);await scan('kata choices');
  for(const v of ['reference','fittings']){location.hash=v;await __W(700);for(const b of document.querySelectorAll('#v-'+v+' [data-sect]')){b.click();await __W(350);await scan(b.dataset.sect)}}
  location.hash='kata';await __W(700);judge('',pq.s.id);document.querySelector('.kset').open=true;await __W(900);await scan('kata voted');
  location.hash='kantei';await __W(1500);setMode('guide');for(let i=0;i<=GQ.length;i++){gstep=i;update();await __W(60);await scan('guide '+(i+1))}sel=new Set(['t_katana','h_gunome','a_nioi']);loaded=null;update();await __W(60);await scan('guide narrowing');setMode('full');for(const p of PARTS){setPart(p[0]);await __W(100);await scan('kantei '+p[0])}
  for(const v of ['smith/masamune','school/soshu','province/Higo','fitting/owari','compare/masamune/sadamune/go','versus/hasebe/suesoshu','versus/tegai/hosho/senjuin','feature/h_notare']){location.hash=v;await __W(1800);await scan(v)}
  location.hash='smiths';await __W(700);$('#smode [data-m="smiths"]').click();await __W(300);await scan('smiths A–Z');$('#smode [data-m="schools"]').click();
  if(innerWidth<=700){$('#mmoreb').click();await __W(500);await scan('more menu');$('#mmore').close()}
  location.hash='smith/masamune';await __W(1500);const im=$('.wgal figure img');if(im){im.click();await __W(500);await scan('photo viewer')}
  $('#lbox')?.remove();$('#dlg').close();$('#aab').click();await __W(300);await scan('display settings');$('#dset').close();
  viewSet('contrast','high');viewSet('text',1.5);for(const v of ['home','kantei','kata','smiths','lineage','library','reference']){location.hash=v;await __W(1200);await scan('high contrast, large text: '+v)}viewApply({});
  viewSet('scheme','dark');viewSet('quiet','on');viewSet('read','easy');for(const v of ['home','kantei','kata/daily','smiths','lineage','library','reference/glossary','smith/masamune']){location.hash=v;await __W(1300);await scan('quiet, easier reading: '+v)}$('#dlg').close();viewApply({});
  for(const c of [null,'high']){viewSet('scheme','light');viewSet('contrast',c);const w='light'+(c?', high contrast: ':': ');for(const v of ['home','kantei','kata','smiths','lineage','market','library','reference/places','reference/glossary','fittings/schools','smith/masamune','compare/masamune/sadamune/go']){location.hash=v;await __W(1300);await scan(w+v)}$('#dlg').close();location.hash='kantei';await __W(700);setMode('full');await __W(200);await scan(w+'full list');$('#aab').click();await __W(300);await scan(w+'display settings');$('#dset').close()}viewApply({});
  __report({ok:!out.length,n:{scans:n},width:want,detail:out.length?`${out.length} violations`:'no violations',problems:out});
});
