/* the home page: opens with no hash, the brand links to it, H goes there, the tradition picker redraws the blade,
   the counts fill in, the room cards and in-page links work */
__run(async()=>{const P=[],ok=(c,m)=>{if(!c)P.push(m)},key=k=>document.body.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true}));
  ok(curView==='home'&&$('#v-home').classList.contains('on'),'no hash does not open home (got '+curView+')');
  ok($('#hblade [data-k="body"]'),'hero blade not drawn');
  await __until(()=>!/…/.test($('#hstats').textContent));
  ok(/\d/.test($('#hstats').textContent)&&!/…|NaN|undefined/.test($('#hstats').textContent),'counts did not fill: '+$('#hstats').textContent);
  ok($('#hden').children.length===5,'expected 5 tradition buttons');
  $('#hden [data-den="Mino"]').click();await __W(300);
  ok($('#hden [data-den="Mino"]').getAttribute('aria-pressed')==='true','Mino not pressed');
  ok(/Mino-den/.test($('#hdtx').textContent),'Mino text not shown');
  /* the redraw itself runs on animation frames, which headless --dump-dom does not give; check it by eye */
  ok([...document.querySelectorAll('#hdtx .hlf a')].every(a=>FEAT[a.getAttribute('href').slice(9)]),'a Look-for link points at an unknown feature');
  ok(SCH[$('#hdtx .hds').getAttribute('href').slice(8)],'school link points at an unknown school');
  ok($('#hrooms').children.length===8&&[...document.querySelectorAll('#hrooms a')].every(a=>ALLV.includes(a.getAttribute('href').slice(1))||a.getAttribute('href')==='#kata'),'room cards wrong');
  location.hash='#lineage';await __W(500);ok(curView==='lineage','left home');
  $('a.brand').click();await __W(500);ok(curView==='home','brand does not go home');
  location.hash='#reference';await __W(400);key('h');await __W(500);ok(curView==='home','H does not go home');
  $('#hden [data-den="Yamashiro"]').click();$('.hdtx .hlf a').click();await __W(700);ok($('#dlg').open&&/^#feature\//.test(location.hash),'Look-for link does not open the feature');
  $('#dclose').click();await __W(500);ok(curView==='home'&&!$('#dlg').open,'closing the card does not return home');
  location.hash='#nonsense';await __W(400);ok(curView==='home','unknown hash does not fall back to home');
  // showView draws the page in an animation frame, which headless does not always give: drive frames with a timer from here
  window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16);
  // a fresh visitor sees no welcome-back line; a kantei in progress shows one
  location.hash='#home';await __W(400);ok($('#hback').hidden,'welcome-back line shows for a fresh visitor');
  $('#hden [data-den="Bizen"]').click();await __W(300);$('.hdtry').click();await __W(500);
  ok(curView==='kantei'&&sel.has('h_juka')&&sel.has('u_midare'),'Try in Kantei did not load the Bizen blade');
  ok($('#toast').classList.contains('on')&&!$('#toastu').hidden,'no undo toast after Try in Kantei');
  location.hash='#home';await __until(()=>curView==='home'&&/kantei has/.test($('#hback').textContent));ok(!$('#hback').hidden&&/kantei has \d+ features/.test($('#hback').textContent),'welcome-back line missing the kantei in progress: '+$('#hback').textContent);
  srs.x=[0,0];location.hash='#kata';await __until(()=>curView==='kata');location.hash='#home';await __until(()=>curView==='home'&&/review card/.test($('#hback').textContent));ok(/1 review card is due/.test($('#hback').textContent),'due review not counted');delete srs.x;
  const b=$('#hden [data-den="Bizen"]');b.focus();b.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',bubbles:true}));await __W(200);
  ok(document.activeElement===$('#hden [data-den="Soshu"]')&&hden==='Soshu','arrow key does not move to the next tradition');
  __report({ok:!P.length,detail:P.length?P.length+' problems':'home page behaves',problems:P});
});
