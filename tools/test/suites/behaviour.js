/* the interactive parts: links inside cards, Back, the trail, stepping through a school, the photo viewer,
   closing, search, stars and notes, weak spots, Anki export, the year lookup and the blank worksheet */
__run(async()=>{const P=[],ok=(c,m)=>{if(!c)P.push(m)},key=k=>document.body.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true})),title=()=>$('#dtitle').textContent;
  // a link inside a card opens the next card on top (it used to close the dialog)
  location.hash='#smiths';await __W(800);
  showCompare(BY.masamune,BY.sadamune);await __W(600);$('#dbody a[data-sid="sadamune"]').click();await __W(600);
  ok($('#dlg').open&&title()==='Sadamune'&&location.hash==='#smith/sadamune','a smith link inside a comparison should open that smith');
  $('#dsub a[data-school]').click();await __W(500);ok(location.hash==='#school/soshu','the school in a card header should open the school');
  $('#dsub a[data-prov]').click();await __W(500);ok(decodeURIComponent(location.hash)==='#province/Sagami','the province in a school header should open the province');
  ok(!$('#dtrail').hidden&&/Sadamune/.test($('#dtrail').textContent),'the trail should list the cards on the way');
  $('#dtrail [data-trail]').click();await __W(700);ok(title()==='Compare','a trail step should go back to that card');
  history.back();await __W(500);
  // telling apart: a cited pair shows on the smith card, its Compare button opens the comparison with the note, and on the school card
  showSmith(BY.shinkai);await __W(900);const apb=$('#dstory .apart [data-cmpab="shinkai/sukehiro"]');ok(apb&&/Sukehiro/.test($('#dstory .apart').textContent)&&$('#dstory .apart sup.cite'),'Shinkai should have a cited telling-apart note against Sukehiro');
  if(apb){apb.click();await __W(900);ok(title()==='Compare'&&/Shinkai is strong in nie/.test($('#cmpb').textContent)&&$('#cmpb .srcs li'),'its Compare button should open the comparison with the cited note and its source')}
  showSchool(SCH.sa);await __W(900);ok(/Kongōbyōe/.test($('#dstory .apart')?.textContent||''),'the Sa school card should have its telling-apart note against Kongōbyōe');
  showSmith(BY.unsho);await __W(900);const dzb=$('#dstory .dozen [data-cmpab="unsho/unji/unju"]');ok(dzb&&/Unji/.test($('#dstory .dozen').textContent)&&$('#dstory .dozen sup.cite'),'Unshō should list Unji and Unju as counted as one, with a citation');
  if(dzb){dzb.click();await __W(900);ok(title()==='Compare'&&/counted as one/.test($('#cmpb').textContent),'its Compare button should open all three with the dōzen note')}
  closeDlg();await __W(500);
  // stepping through a school with the arrow keys
  showSmith(BY.sadamune);await __W(600);key('ArrowRight');await __W(500);ok(title()==='Sekishū Naotsuna','→ should open the next smith of the school');
  key('ArrowLeft');await __W(500);ok(title()==='Sadamune','← should come back');
  // photo viewer
  showSmith(BY.masamune);await __W(1200);const im=$('.wgal figure img');ok(im,'Masamune should have a gallery');
  if(im){im.click();await __W(300);ok($('#lbox')&&/1 of \d/.test($('#lbox').textContent),'a gallery photo should open in the viewer');key('ArrowRight');await __W(200);ok(/2 of \d/.test($('#lbox .lbc').textContent),'→ should step to the next photo');
    $('#dlg').dispatchEvent(new Event('cancel',{cancelable:true}));await __W(400);ok(!$('#lbox')&&$('#dlg').open,'Esc should close the viewer and leave the card open')}
  $('#dlg').dispatchEvent(new Event('cancel',{cancelable:true}));await __W(500);ok(!$('#dlg').open,'Esc should then close the card');
  // search: words in any order, macrons optional, famous first, recently viewed
  document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'k',ctrlKey:true,bubbles:true}));await __W(500);
  ok($('#qjr [data-recent]'),'empty search should list recently viewed cards');
  const q=async(s,want)=>{const i=$('#qji');i.value=s;i.dispatchEvent(new Event('input'));await __W(150);const t=$('#qjr li button')?.textContent||'';ok(t.includes(want),`search "${s}" should put ${want} first, got "${t.slice(0,40)}"`)};
  await q('kunitoshi rai','Rai Kunitoshi');await q('Houshou','Hōshō');await q('yoshimitsu','Awataguchi Yoshim');await q('tsuba higo','Higo');
  closeDlg();await __W(500);
  // star and notes, then the My smiths filter
  showSmith(BY.masamune);await __W(500);$('[data-star="masamune"]').click();const ta=$('#mynote');ta.value='test note';ta.dispatchEvent(new Event('input',{bubbles:true}));await __W(600);
  const mine=JSON.parse(localStorage.getItem('shinogi.mine')||'{}');ok(mine.masamune&&mine.masamune.s&&mine.masamune.n==='test note','star and note should be saved');
  closeDlg();await __W(400);location.hash='#smiths';await __W(500);$('#smode [data-m="smiths"]').click();await __W(200);$('#ssort').value='mine';$('#ssort').dispatchEvent(new Event('input',{bubbles:true}));await __W(300);
  ok([...document.querySelectorAll('#smlist .smc')].length===1,'My smiths should list the starred smith');$('#ssort').value='name';$('#ssort').dispatchEvent(new Event('input',{bubbles:true}));
  // weak spots after a few missed votes
  location.hash='#kata';await __W(1000);await storyData();pq.s=BY.unji;pq.done=false;$('#pguess').value='Unrui Unsho';$('#pguess').form.requestSubmit();await __W(300);ok(/当同然/.test($('#presult').textContent),'a vote for Unshō on an Unji blade should be graded atari-dōzen');$('#pskip').click();await __W(300);
  pq.s=BY.kinmichi;pq.done=false;$('#pguess').value=BY.kanemichi.name;$('#pguess').form.requestSubmit();await __W(300);ok(/当同然.*family/.test($('#presult').textContent),'a vote for Kanemichi on a blade by his son Kinmichi should be graded atari-dōzen');$('#pskip').click();await __W(300);
  pq.s=BY.kunisada1;pq.done=false;$('#pguess').value=BY.kunisuke1.name;$('#pguess').form.requestSubmit();await __W(300);ok(/当同然.*Saitō/.test($('#presult').textContent),'a vote for Kunisuke on a Kunisada blade (fellow Horikawa pupils, one Saitō group) should be graded atari-dōzen');$('#pskip').click();await __W(300);
  for(let i=0;i<4;i++){$('#pguess').value='Masamune';$('#pguess').form.requestSubmit();await __W(200);$('#pskip').click();await __W(200)}
  ok(/Smiths you miss/.test($('#weakb').textContent)&&$('#weakb .chip[data-sid]'),'missed blades should appear under weak spots');
  // Anki export of the feature deck
  let cap='';const oc=URL.createObjectURL;URL.createObjectURL=b=>{b.text().then(t=>cap=t);return oc(b)};const ac=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){};
  $('#srsdeck [data-deck="feat"]').click();await __W(200);$('#srsanki').click();await __W(600);URL.createObjectURL=oc;HTMLAnchorElement.prototype.click=ac;
  ok(cap.startsWith('#separator:tab')&&cap.split('\n').length>100,'Anki export should produce a tab-separated deck');
  // who was working in a year
  location.hash='#reference';await __W(800);$('#nq').value='寛文';$('#ny').value='3';$('#nq').dispatchEvent(new Event('input',{bubbles:true}));$('#ny').dispatchEvent(new Event('input',{bubbles:true}));await __W(300);
  ok(/Smiths around 1663/.test($('#nout').textContent),'Kanbun 3 should list smiths around 1663');
  // blank worksheet
  const pr=window.print;let printed=0;window.print=()=>{printed=document.querySelectorAll('#pblank li').length};location.hash='#kantei';await __W(400);$('#kblank').click();window.print=pr;
  ok(printed>150,'the blank worksheet should list every feature');
  // lineage timeline: the wheel glides the zoom around the pointer; it never zooms out past filling the window; the window keeps its height
  const rafWas=window.requestAnimationFrame;window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16); /* headless virtual time barely runs animation frames */
  location.hash="#lineage";await __W(1200);$('#lmode [data-m="map"]').click();await __W(800);{const w=$("#lwrap"),sv=$("#lsvg"),w0=+sv.getAttribute("width"),h0=w.clientHeight,r=w.getBoundingClientRect(),cx=200,cy=150,sp=()=>(r.left+cx-sv.getBoundingClientRect().left)/lz,px=sp();
    w.dispatchEvent(new WheelEvent("wheel",{deltaY:-100,clientX:r.left+cx,clientY:r.top+cy,bubbles:true,cancelable:true}));await __W(1600);
    ok(+sv.getAttribute("width")>w0*1.1,"the mouse wheel should zoom in");ok(Math.abs(sp()-px)<3,"the zoom should stay centred on the pointer");
    const tp=new WheelEvent("wheel",{deltaY:13.5,deltaX:2,clientX:r.left+cx,clientY:r.top+cy,bubbles:true,cancelable:true});w.dispatchEvent(tp);ok(!tp.defaultPrevented,"trackpad scrolling should pan, not zoom");
    $("#lz0").click();await __W(900);ok(Math.abs(+sv.getAttribute("width")-w0)<=1&&$("#lz0").textContent==="100%","100% should reset the zoom");
    for(let i=0;i<12;i++){$("#lzout").click();await __W(120)}await __W(900);const sw=+sv.getAttribute("width"),sh=+sv.getAttribute("height");
    ok(sw>=w.clientWidth-1&&sh>=w.clientHeight-1||sw<=w0&&lz===1,`zooming out should stop when the chart fills the window (${sw}×${sh} in ${w.clientWidth}×${w.clientHeight})`);ok($("#lzout").disabled,"− should be disabled at the limit");
    ok(w.clientHeight===h0,`the chart window should keep its height (${h0} → ${w.clientHeight})`);$("#lz0").click();await __W(900);$('#lmode [data-m="tree"]').click();await __W(500)}
  window.requestAnimationFrame=rafWas;
  // story search finds passages and highlights them on the card; the timeline keeps periods and traditions pinned
  document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'k',ctrlKey:true,bubbles:true}));await __W(1200);{const i=$('#qji');i.value='hideyoshi';i.dispatchEvent(new Event('input'));await __W(150);
    const p=$('#qjr [data-qp]');ok(p&&p.querySelector('mark'),'story search should list passages with the words marked');if(p){p.click();await __W(1200);ok(document.querySelector('#dbody mark.qhl'),'opening a passage should highlight it on the card')}closeDlg();await __W(400)}
  location.hash='#lineage';await __W(1000);$('#lmode [data-m="map"]').click();await __W(800);{const w=$('#lwrap');w.scrollLeft=1500;w.dispatchEvent(new Event('scroll'));await __W(100);
    ok(!$('#lper').hidden&&/Muromachi|Sengoku|Shintō/.test($('#lper').textContent),'the timeline should pin period names along the top');ok($('#llane').classList.contains('on')&&$('#llane .ll'),'the tradition names should pin on the left after panning');
    $('#lmode [data-m="tree"]').click();await __W(500);ok($('#lper').hidden,'the pinned header belongs to the timeline only')}
  // school strip on smith cards, Surprise me, today's blade history
  showSmith(BY.sadamune);await __W(800);{const hd=$('#dlg .dh'),cs=getComputedStyle(hd),r=hd.getBoundingClientRect();ok(cs.display==='flex'&&r.width>300&&r.height<220,`the card header should keep its layout (${cs.display}, ${Math.round(r.width)}×${Math.round(r.height)}); a class name may be reused`)}
ok($('#dbody .sstrip .ssr.me')&&$('#dbody').querySelectorAll('.sstrip .ssr').length>2,'a smith card should place the smith among their schoolmates');
  {const b=$('#dbody .ssr:not(.me)'),id=b.dataset.sid;b.click();await __W(700);ok(location.hash==='#smith/'+id,'a schoolmate bar should open that smith')}closeDlg();await __W(400);
  document.body.dispatchEvent(new KeyboardEvent('keydown',{key:'k',ctrlKey:true,bubbles:true}));await __W(800);$('[data-surprise]').click();await __W(700);ok(/^#smith\//.test(location.hash),'Surprise me should open a smith');closeDlg();await __W(400);
  location.hash='#practice';await __W(1000);ok($('#dyhist').querySelectorAll('.dyc').length===30,'today’s blade should show a 30-day history');
  // the map moves with the arrow keys and keeps one tab stop; a school prints a study sheet
  location.hash='#reference';await __W(1000);{const b=document.querySelector('#pmap .pm[data-pm="Bizen"]');b.focus();b.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',bubbles:true}));await __W(50);
    ok(document.activeElement.dataset.pm==='Harima'&&document.querySelectorAll('#pmap .pm[tabindex="0"]').length===1,'→ from Bizen should move to Harima, keeping one tab stop')}
  {let sheet='';const pw=window.print;window.print=()=>{sheet=$('#pblank').innerText};showSchool(SCH.soshu);await __W(500);$('[data-printschool]').click();await __W(700);window.print=pw;document.body.classList.remove('blankprint');
    ok(/Kantei points/.test(sheet)&&/The story/.test(sheet)&&/leading smith: Masamune/.test(sheet)&&/Lines in the lineage/.test(sheet)&&/Sources/.test(sheet)&&$('#pblank svg path')&&/Smiths by date/.test(sheet),'a school should print a study sheet with its story, leading smith, map and lineage');closeDlg();await __W(400)}
  // market: paste a listing, import CSV, mark sold (asking kept), edit, price picture
  {const keep=market;market=[];location.hash='#market';await __W(800);
    const o=parseListing('Katana: Bizen Osafune Sukesada (Hikobei)\nNBTHK Tokubetsu Hozon\nNagasa 70.6 cm\nPrice: ¥2,800,000\nhttps://www.aoijapan.com/x/');
    ok(o.smith==='Sukesada (Hikobei)'&&o.cert==='Tokubetsu Hozon'&&o.nagasa===70.6&&o.price===2800000&&o.cur==='JPY'&&o.dealer==='Aoi Art','a pasted listing should yield smith, paper, nagasa, price and dealer: '+JSON.stringify(o));
    const j=parseListing('短刀 銘 来国俊\n特別重要刀剣\n刃長：25.2センチ\n商談中');ok(j.smith==='Rai Kunitoshi'&&j.cert==='Tokubetsu Juyo'&&j.nagasa===25.2&&j.status==='On hold'&&j.title==='Tantō','a Japanese listing should parse too: '+JSON.stringify(j));
    ok(parseListing('Nagasa: 2 shaku 3 sun 5 bu').nagasa===71.2,'shaku-sun-bu should convert to cm');
    const csv='smith,description,dealer,paper,status,date,price,currency\nMasamune,"Tantō, ""Hōchō""",Aoi Art,Juyo,Sold,2025-03-01,3000000,JPY\nSadamune,Katana,,tokubetsu hozon,for sale,2025-06-10,20000,USD';
    let r=importCSV(csv);ok(r.add.length===2&&r.add[0].smithId==='masamune'&&r.add[0].title==='Tantō, "Hōchō"'&&r.add[1].cert==='Tokubetsu Hozon','CSV import should read quoted fields and normalise paper');r.add.forEach(m=>market.push(m));ok(importCSV(csv).dup===2,'re-importing should skip duplicates');
    renderMarket();const id=r.add[1].id;$(`[data-sold="${id}"]`).click();const f=await __until(()=>$('[data-soldf]'));f.elements.p.value='18000';f.requestSubmit();const sd=await __until(()=>{const m=market.find(m=>m.id===id);return m&&m.status==='Sold'?m:null})||market.find(m=>m.id===id);
    ok(sd.status==='Sold'&&sd.price===18000&&sd.ask&&sd.ask.p===20000,'marking sold should keep the asking price');
    $(`[data-edit="${id}"]`).click();await __W(350);ok($('#f_smith').value==='Sadamune'&&$('#f_save').textContent==='Update entry','Edit should load the entry into the form');$('#f_title').value='Katana, shirasaya';$('#mform').requestSubmit();await __W(50);
    ok(market.length===2&&market.find(m=>m.id===id).title==='Katana, shirasaya'&&market.find(m=>m.id===id).ask?.p===20000,'updating should replace the entry and keep its asking price');
    ok($('#mprice .mpt')&&/Juyo/.test($('#mprice').textContent),'the price picture should summarise by paper');
    market=keep;renderMarket()}
  // province map, path finder, daily blade, school quiz, fittings filter, opened marks
  location.hash='#reference';await __W(1200);ok(document.querySelectorAll('#pmap .pm').length===48,'the map should show 48 provinces');
  document.querySelector('#pmap .pm[data-pm="Bizen"]').dispatchEvent(new Event('pointerover',{bubbles:true}));ok(/Bizen/.test($('#pinfo').textContent),'hovering a province should preview it');
  document.querySelector('#pmap .pm[data-pm="Mino"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));$('#pmap').dispatchEvent(new Event('pointerleave'));await __W(50);ok(/Mino/.test($('#pinfo').textContent)&&$('#pinfo [data-prov="Mino"]'),'a clicked province should stay pinned after the pointer leaves');$('#pinfo [data-pmunpin]').click();ok(!/Mino/.test($('#pinfo h3').textContent),'Unpin should return to the summary');
  $('#pmper [data-pp="shinto"]').click();await __W(100);ok(/Shintō/.test($('#pinfo').textContent),'the period filter should change the summary');$('#pmper [data-pp="all"]').click();
  location.hash='#lineage';await __W(1200);$('#lpath').value='Rai Kunitoshi';$('#lpath').dispatchEvent(new Event('change'));await __W(100);ok($('#lpathout .lpchain li')?.parentElement.children.length>=2,'a path should be traced between two smiths');
  location.hash='#practice';await __W(1500);ok($('#dyfeat').children.length>=3&&$('#dyblade').querySelector('path'),'today’s blade should show features and a drawing');
  ok($('#schopts').children.length===4,'the school quiz should offer four schools');
  location.hash='#fittings';await __W(1000);const fb=$('#ffq'),before=document.querySelectorAll('#fsch [data-fit]').length;fb.value='Kinai';fb.dispatchEvent(new Event('input',{bubbles:true}));await __W(200);const aft=document.querySelectorAll('#fsch [data-fit]').length;fb.value='zzqx';fb.dispatchEvent(new Event('input',{bubbles:true}));await __W(100);const none=document.querySelectorAll('#fsch [data-fit]').length;ok(aft>0&&aft<FIT.schools.length&&none===0,`(${FIT.schools.length}→${aft}→${none}) `+'the fittings filter should narrow the list');fb.value='';fb.dispatchEvent(new Event('input',{bubbles:true}));
  location.hash='#smiths';await __W(800);$('#smode [data-m="smiths"]').click();$('#sq').value='Masamune';$('#sq').dispatchEvent(new Event('input',{bubbles:true}));await __W(300);ok(document.querySelector('#smlist .smc.seen[data-sid="masamune"]'),'smiths opened before should be marked');
  // "read this mei" on a card two deep: closing steps back through history, which used to undo the jump to Reference
  {location.hash='#smiths';await __W(600);showCompare(BY.masamune,BY.sadamune);await __W(500);
   let rb=null;for(const x of S){showSmith(x);await __W(120);rb=$('#dbody [data-readmei]');if(rb)break}
   ok(rb,'some smith card should have a read-this-mei link');
   if(rb){const t=rb.dataset.readmei;rb.click();await __W(1200);ok(!$('#dlg').open&&location.hash==='#reference'&&$('#mei').value===t,`read-this-mei should close the card and open the reader (hash ${location.hash}, open ${$('#dlg').open})`)}}
  // printing the kantei sheet adds the leading smith's whole story, their school's write-up and story, every source and further reading
  location.hash='#kantei';await __W(400);await storyData();dispatchEvent(new Event('beforeprint'));
  {const ps=$('#pstory'),top=last[0].s,sc=SCH[top.sid],D=STORYD;
   ok(ps.textContent.includes(top.name)&&ps.textContent.includes(sc.hist.slice(0,40)),'print lacks the leading smith or the school write-up');
   const want=(D.smith[top.id]?.p||[]).concat(D.school[sc.id]?.p||[]).map(t=>t.replace(/\s*\[\[[^\]]+\]\]/g,'').slice(0,30));
   ok(want.every(t=>ps.textContent.includes(t)),'print lacks part of a story');
   ok(ps.querySelectorAll('.srcs').length>=1&&ps.querySelectorAll('.srcs a[href^="http"]').length>0,'print has no sources');
   ok(!ps.querySelector('[id^="cite-"]'),'print copies the card citation ids');}
  dispatchEvent(new Event('afterprint'));ok(!$('#pstory').innerHTML,'print section not emptied afterwards');
  // a smith card prints its own pack (oshigata first), not the kantei leader's
  location.hash='#smith/nagamitsu';await __W(600);ok(!$('#dprint').hidden,'no Print button on a smith card');
  {const wp=window.print;let txt='',osh=0;window.print=()=>{dispatchEvent(new Event('beforeprint'));txt=$('#pstory').textContent;osh=$('#pstory').querySelectorAll('.poshi svg [data-k="body"]').length;dispatchEvent(new Event('afterprint'))};
   $('#dprint').click();await __W(500);window.print=wp;
   ok(txt.includes(BY.nagamitsu.name)&&txt.includes('shinogi.art/#smith/nagamitsu')&&!/Leading smith/.test(txt),'smith card print is wrong');
   ok(osh===1,'smith card print has no drawn oshigata');
   ok(!document.body.classList.contains('cardprint'),'card print mode left on');}
  // a school card's Print gives the school sheet, which opens with the school's oshigata
  location.hash='#school/rai';await __W(600);
  {const wp=window.print;let osh=0,txt='';window.print=()=>{osh=$('#pblank').querySelectorAll('.poshi svg [data-k="body"]').length;txt=$('#pblank').textContent};$('#dprint').click();await __W(1500);window.print=wp;
   ok(osh===1&&txt.includes(SCH.rai.n),'school sheet lacks its oshigata');document.body.classList.remove('blankprint')}
  // the Kantei sheet's own oshigata, and other cards
  location.hash='#kantei';await __W(400);dispatchEvent(new Event('beforeprint'));ok($('#pkoshi .poshi svg [data-k="body"]'),'kantei print lacks the oshigata');dispatchEvent(new Event('afterprint'));ok(!$('#pkoshi').innerHTML,'kantei oshigata not cleared');
  location.hash='#compare/masamune/sadamune';await __W(700);
  {const wp=window.print;let n=0;window.print=()=>{dispatchEvent(new Event('beforeprint'));n=$('#pstory').querySelectorAll('.poshi svg [data-k="body"]').length;dispatchEvent(new Event('afterprint'))};$('#dprint').click();await __W(3500);window.print=wp;ok(n===2,'compare print should have one oshigata per smith, got '+n)}
  location.hash='#feature/h_choji';await __W(500);ok(!$('#dprint').hidden,'no Print button on a feature card');
  $('#dclose').click();await __W(400);
  __report({ok:!P.length,detail:P.length?`${P.length} failed`:'all interactions behave',problems:P});
},5000);
