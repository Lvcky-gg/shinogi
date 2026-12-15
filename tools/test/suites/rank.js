/* kantei self-test: load each smith's own profile (as "Load this profile" does) and see where the engine ranks
   that smith. Fails if fewer than 85% land in the top five (it was 229 of 257 in December 2026). */
__run(async()=>{let n=0,top1=0,top5=0,school=0,g5=0;const worst=[];
  for(const s of S){if(!Object.keys(s.own||{}).length)continue;loadProfile(s.f,s.per,yr(s),{id:s.id});/* by score alone, without the lead a loaded profile is given */const r=score().sort((a,b)=>b.sc-a.sc),me=r.find(x=>x.s.id===s.id);
    const above=r.filter(x=>x.sc>me.sc+1e-9).length,top=r.filter(x=>x.sc>=r[0].sc-1e-9);n++;if(!above)top1++;if(above<5)top5++;else worst.push(`${s.id} #${above+1}`);if(top.some(x=>x.s.sid===s.sid))school++;const rg=groupCands(r),gi=rg.findIndex(x=>x.s.id===s.id||x.same.some(o=>o.id===s.id));if(gi>=0&&gi<5)g5++}
  const pc=x=>Math.round(100*x/n)+'%';
  __report({ok:top5/n>=.85&&g5>=top5,detail:`${n} smiths with their own points: first ${top1} (${pc(top1)}), top five ${top5} (${pc(top5)}), right school on top ${school} (${pc(school)}); as the results list shows them, with tied schoolmates grouped, top five ${g5} (${pc(g5)})`,problems:worst.slice(0,12).map(w=>'ranked low: '+w)});
});
