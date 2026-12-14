/* axe-core on every view and a few open cards, including the photo viewer. "skip-link" is ignored: the view
   links (#kantei, #kata…) are router links, not skip links. */
__run(async()=>{const out=[];const scan=async w=>{const r=await axe.run(document,{resultTypes:['violations']});r.violations.filter(x=>x.id!=='skip-link').forEach(x=>out.push(`${w}: ${x.id} (${x.impact}) ×${x.nodes.length} ${x.nodes.slice(0,2).map(n=>n.target.join(' ')).join(' ; ')}`))};
  for(const v of ['home','kantei','smiths','lineage','fittings','kata','reference','library','market']){location.hash=v;await __W(1500);await scan(v)}
  for(const v of ['smith/masamune','school/soshu','province/Higo','fitting/owari','compare/masamune/sadamune/go','feature/h_notare']){location.hash=v;await __W(1800);await scan(v)}
  location.hash='smith/masamune';await __W(1500);const im=$('.wgal figure img');if(im){im.click();await __W(500);await scan('photo viewer')}
  __report({ok:!out.length,detail:out.length?`${out.length} violations`:'no violations',problems:out});
});
