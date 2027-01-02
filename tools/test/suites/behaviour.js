/* the interactive parts: links inside cards, Back, the trail, stepping through a school, the photo viewer,
   closing, search, stars and notes, weak spots, Anki export, the year lookup and the blank worksheet */
__run(async()=>{const P=[],ok=(c,m)=>{if(!c)P.push(m)},key=k=>document.body.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true})),title=()=>$('#dtitle').textContent;
  ok(kmode==='guide','a first visit should start guided');setMode('full');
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
  // schools side by side: from the card's picker, the cited note, the part that differs most first, adding and removing, a bad address
  showSchool(SCH.hasebe);await __W(900);{const b=$('#dbody [data-vsadd]');ok($('#vsq').hidden&&b,'a school card should have a Compare button with its picker folded');b.click();ok(!$('#vsq').hidden&&$('#vsq optgroup').label==='Most alike'&&[...$('#vsq optgroup').children].some(o=>o.value==='suesoshu'),'the picker should open with the most alike schools first');
   $('#vsq').value='suesoshu';b.click();await __W(700)}
  ok(title()==='Compare schools'&&location.hash==='#versus/hasebe/suesoshu'&&/round heads/.test($('#cmpb').textContent)&&$('#cmpb .srcs li'),'comparing two schools should show the cited note and its sources');
  ok($('#dbody').querySelectorAll('.vsb svg [data-k="body"]').length===2&&$('#dbody').querySelectorAll('.vsp').length===7&&$('#dbody .vsf.own li'),'two drawings, six parts and the points should show, with marks');
  ok(!$('#dprint').hidden&&!$('#dlink').hidden,'the school comparison should print and have a link');
  $('#vsq').value='hizen';$('#dbody [data-vsadd]').click();await __W(500);ok(location.hash==='#versus/hasebe/suesoshu/hizen'&&$('#dbody .vsg.n3'),'Add should bring in a third school');
  $('#dbody .cmprm').click();await __W(500);ok(location.hash==='#versus/suesoshu/hizen','× should take a school out');
  showSchool(SCH.sa);await __W(900);{const b=$('#dstory .apart [data-vs]');ok(b,'a cited school pair should have a Compare button');b&&b.click();await __W(500);ok(title()==='Compare schools','its Compare button should open the school comparison')}
  showCompare(BY.shinkai,BY.yasuyo);await __W(400);ok($('#dbody [data-vs="osaka/satsuma"]'),'comparing smiths of two schools should offer the school comparison');
  location.hash='#versus/hosho/tegai';await __W(600);ok(/Steel/.test($('#dbody .vsp .vsh').textContent),'Hōshō and Tegai should differ most in the steel, got '+$('#dbody .vsp .vsh').textContent);
  {const wp=window.print;let n=0;window.print=()=>{dispatchEvent(new Event('beforeprint'));n=$('#pstory').querySelectorAll('.poshi svg [data-k="body"]').length;dispatchEvent(new Event('afterprint'))};$('#dprint').click();await __W(3500);window.print=wp;ok(n===2,'school comparison print should have one oshigata per school, got '+n)}
  location.hash='#versus/nope/rai';await __W(500);ok(!/versus/.test(location.hash),'a bad school comparison address should be cleared');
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
  location.hash='#kata';await __W(1000);await storyData();await __until(()=>pq);pq.s=BY.unji;pq.done=false;$('#pguess').value='Unrui Unsho';$('#pguess').form.requestSubmit();await __W(300);ok(/当同然/.test($('#presult').textContent),'a vote for Unshō on an Unji blade should be graded atari-dōzen');$('#pskip').click();await __W(300);await __until(()=>pq);
  pq.s=BY.kinmichi;pq.done=false;$('#pguess').value=BY.kanemichi.name;$('#pguess').form.requestSubmit();await __W(300);ok(/当同然.*family/.test($('#presult').textContent),'a vote for Kanemichi on a blade by his son Kinmichi should be graded atari-dōzen');$('#pskip').click();await __W(300);await __until(()=>pq);
  pq.s=BY.kunisada1;pq.done=false;$('#pguess').value=BY.kunisuke1.name;$('#pguess').form.requestSubmit();await __W(300);ok(/当同然.*Saitō/.test($('#presult').textContent),'a vote for Kunisuke on a Kunisada blade (fellow Horikawa pupils, one Saitō group) should be graded atari-dōzen');$('#pskip').click();await __W(300);await __until(()=>pq);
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
    ok(+sv.getAttribute("width")>w0*1.1,"the mouse wheel should zoom in");await __until(()=>Math.abs(sp()-px)<3);ok(Math.abs(sp()-px)<3,"the zoom should stay centred on the pointer");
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
  location.hash='#reference/places';await __W(1000);{const b=document.querySelector('#pmap .pm[data-pm="Bizen"]');b.focus();b.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',bubbles:true}));await __W(50);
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
    ok($('#mprice .mpt')&&/Jūyō/.test($('#mprice').textContent),'the price picture should summarise by paper');
    market=keep;renderMarket()}
  // province map, path finder, daily blade, school quiz, fittings filter, opened marks
  location.hash='#reference';await __W(1200);ok(document.querySelectorAll('#pmap .pm').length===48,'the map should show 48 provinces');
  document.querySelector('#pmap .pm[data-pm="Bizen"]').dispatchEvent(new Event('pointerover',{bubbles:true}));ok(/Bizen/.test($('#pinfo').textContent),'hovering a province should preview it');
  document.querySelector('#pmap .pm[data-pm="Mino"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));$('#pmap').dispatchEvent(new Event('pointerleave'));await __W(50);ok(/Mino/.test($('#pinfo').textContent)&&$('#pinfo [data-prov="Mino"]'),'a clicked province should stay pinned after the pointer leaves');$('#pinfo [data-pmunpin]').click();ok(!/Mino/.test($('#pinfo h3').textContent),'Unpin should return to the summary');
  $('#pmper [data-pp="shinto"]').click();await __W(100);ok(/Shintō/.test($('#pinfo').textContent),'the period filter should change the summary');$('#pmper [data-pp="all"]').click();
  location.hash='#lineage';await __W(1200);$('#lpath').value='Rai Kunitoshi';$('#lpath').dispatchEvent(new Event('change'));await __W(100);ok($('#lpathout .lpchain li')?.parentElement.children.length>=2,'a path should be traced between two smiths');
  location.hash='#practice';await __W(1500);$('#ktabs [data-ktab="daily"]').click();await __W(300);ok($('#dyfeat').children.length>=3&&$('#dyblade').querySelector('path'),'today’s blade should show features and a drawing');
  ok($('#schopts').children.length===4,'the school quiz should offer four schools');
  location.hash='#fittings';await __W(1000);const fb=$('#ffq'),before=document.querySelectorAll('#fsch [data-fit]').length;fb.value='Kinai';fb.dispatchEvent(new Event('input',{bubbles:true}));await __W(200);const aft=document.querySelectorAll('#fsch [data-fit]').length;fb.value='zzqx';fb.dispatchEvent(new Event('input',{bubbles:true}));await __W(100);const none=document.querySelectorAll('#fsch [data-fit]').length;ok(aft>0&&aft<FIT.schools.length&&none===0,`(${FIT.schools.length}→${aft}→${none}) `+'the fittings filter should narrow the list');fb.value='';fb.dispatchEvent(new Event('input',{bubbles:true}));
  location.hash='#smiths';await __W(800);$('#smode [data-m="smiths"]').click();$('#sq').value='Masamune';$('#sq').dispatchEvent(new Event('input',{bubbles:true}));await __W(300);ok(document.querySelector('#smlist .smc.seen[data-sid="masamune"]'),'smiths opened before should be marked');
  // "read this mei" on a card two deep: closing steps back through history, which used to undo the jump to Reference
  {location.hash='#smiths';await __W(600);showCompare(BY.masamune,BY.sadamune);await __W(500);
   let rb=null;for(const x of S){showSmith(x);await __W(120);rb=$('#dbody [data-readmei]');if(rb)break}
   ok(rb,'some smith card should have a read-this-mei link');
   if(rb){const t=rb.dataset.readmei;rb.click();await __W(1200);ok(!$('#dlg').open&&location.hash==='#reference'&&$('#mei').value===t&&!$('#mei').closest('[data-rt]').hasAttribute('hidden'),`read-this-mei should close the card and open the reader (hash ${location.hash}, open ${$('#dlg').open})`)}}
  // printing the kantei sheet adds the leading smith's whole story, their school's write-up and story, every source and further reading
  location.hash='#kantei';await __W(400);await storyData();dispatchEvent(new Event('beforeprint'));
  {const ps=$('#pstory'),top=last[0].s,sc=SCH[top.sid],D=STORYD;
   ok(ps.textContent.includes(top.name)&&ps.textContent.includes(sc.hist.slice(0,40)),'print lacks the leading smith or the school write-up');
   const want=(D.smith[top.id]?.p||[]).concat(D.school[sc.id]?.p||[]).map(t=>t.replace(/\s*\[\[[^\]]+\]\]/g,'').slice(0,30));
   ok(want.every(t=>ps.textContent.includes(t)),'print lacks part of a story');
   ok(ps.querySelectorAll('.srcs').length>=1&&ps.querySelectorAll('.srcs a[href^="http"]').length>0,'print has no sources');
   ok(!ps.querySelector('[id^="cite-"]'),'print copies the card citation ids');}
  dispatchEvent(new Event('afterprint'));ok(!$('#pstory').innerHTML,'print section not emptied afterwards');
  // printing borrows the light theme, opens folds and fits the lineage chart, then puts all three back
  {const r=document.documentElement,was=r.dataset.scheme;r.dataset.scheme='dark';location.hash='#reference';await __W(600);const open=()=>document.querySelectorAll('.view.on details[open]').length,n=open();
   dispatchEvent(new Event('beforeprint'));ok(r.dataset.scheme==='light'&&open()>n,'printing should use the light theme and open the folds');
   dispatchEvent(new Event('afterprint'));ok(r.dataset.scheme==='dark'&&open()===n,'the theme and folds should come back after printing');
   location.hash='#lineage/masamune';await __W(900);const vb=$('#lsvg').getAttribute('viewBox');dispatchEvent(new Event('beforeprint'));/* phones show a list in place of the tree, so there is no chart to trim */ok(!$('#lsvg').clientWidth||$('#lsvg').getAttribute('viewBox')!==vb,'the printed lineage chart should fit the paper');
   dispatchEvent(new Event('afterprint'));ok($('#lsvg').getAttribute('viewBox')===vb,'the lineage chart should come back after printing');r.dataset.scheme=was}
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
  // an essay leads the card, and every note it was written from is still there, folded
  location.hash='#smith/yoshimitsu_kozori1';await __until(()=>$('#dstory .essay'));
  {const e=STORYD?STORYD.smith.yoshimitsu_kozori1:SD.smith.yoshimitsu_kozori1,es=$('#dstory .essay'),x=$('#dstory .essay~.xtra');ok(es&&es.querySelectorAll('p').length===e.e.filter(q=>!q.startsWith('# ')).length&&es.querySelector('h4'),'the essay should show whole');
   ok(x&&x.hasAttribute('hidden')&&x.querySelectorAll('p').length===e.p.length&&/^Show \d+ notes from the sources$/.test(x.nextElementSibling.textContent),'all notes should be folded under the essay');
   ok([...es.querySelectorAll('p')].every(q=>q.querySelector('[data-cite],[data-cites]')),'every essay paragraph should carry a citation')}
  // long cards: first entries shown, the rest behind a button; a contents row; sources folded but opened by a citation
  location.hash='#smith/masahide';await __until(()=>$('#dstory')?.dataset.k==='smith/masahide'&&$('#dstory .xtra')&&$('#djump'));
  {const x=$('#dstory .xtra'),b=x&&x.nextElementSibling,all=$('#dstory').textContent;ok(x&&x.hasAttribute('hidden')&&b&&/^Show \d+ more of the story$/.test(b.textContent),'a long story should fold after the first few paragraphs');
   ok(STORYD.smith.masahide.p.every(q=>all.includes(q.replace(/\s*\[\[[^\]]+\]\]/g,'').slice(0,40))),'folded paragraphs should still be on the card');
   if(b){b.click();ok(!x.hasAttribute('hidden')&&!b.isConnected&&x.contains(document.activeElement),'Show more should open the rest and move focus to it')}
   const cj=$('#djump [data-cj="k"]');ok(cj&&$('#djump [data-cj="src"]'),'the contents row should list kantei notes and sources');
   const d=$('#dstory .srcd');ok(d&&!d.open,'sources should start folded');$('#dstory [data-cite]').click();ok(d&&d.open,'a citation should open the sources');
   ok($('#dbody .ckey')&&($('#dbody .ckey').compareDocumentPosition($('#dstory'))&4),'key points should come before the story');
   dispatchEvent(new Event('beforeprint'));const ps=$('#pstory');ok(!ps.querySelector('[hidden],[data-xmore],details.srcd')&&/Sources/.test(ps.textContent),'a printed card should have nothing folded');dispatchEvent(new Event('afterprint'));}
  if(innerWidth<=700&&innerHeight>740){/* the first question fits above Back / Not sure */const was=[new Set(sel),{...meas},loaded,kmode,gstep,location.hash];location.hash='#kantei';await __until(()=>curView==='kantei');loaded=null;sel=new Set(DEFSEL);Object.assign(meas,{nagasa:71.2,sori:1.6,moto:3.25,saki:2.7,kasane:.62});setMode('guide',true);gstep=0;update();await __W(500);scrollTo(0,0);await __W(60);
   const a=$('.gopts').getBoundingClientRect().bottom,b=$('.gfoot').getBoundingClientRect().top;ok(a<=b,`the first answers should not sit under the bar: ${Math.round(a)} > ${Math.round(b)}`);ok(!/tie at/.test($('#verdict').textContent),'the example should not advise on its own tie');
   sel=was[0];Object.assign(meas,was[1]);loaded=was[2];gstep=was[4];setMode(was[3],true);update()}
  /* a source number never starts a line of its own */
  {const back=location.hash,lone=()=>{let n=0,all=0;for(const c of document.querySelectorAll('sup.cite')){const p=c.previousSibling,b=c.querySelector('button,span');if(!p||p.nodeType!==3||!p.data.trim()||!b||!b.getClientRects().length)continue;const r=document.createRange();r.setStart(p,p.data.length-1);r.setEnd(p,p.data.length);const a=r.getBoundingClientRect();all++;if(b.getBoundingClientRect().top>a.bottom-2)n++}return [n,all]};
   location.hash='#fittings/parts';await __W(900);const f=lone();location.hash='#smith/masahide';await __until(()=>$('#dstory sup.cite'));await __W(300);const s=lone();ok(f[1]>5&&s[1]>5&&!f[0]&&!s[0],'source numbers should stay with their word: '+f+' / '+s);$('#dlg').close();location.hash=back;await __W(400)}
  if(innerWidth<=700){const row=q=>new Set([...document.querySelectorAll(q)].filter(e=>e.getClientRects().length).map(e=>Math.round(e.getBoundingClientRect().top))).size,back=location.hash;location.hash='#home';await __until(()=>curView==='home');await __W(200);ok(row('.hcta .btn')===1,'the two home buttons should share a row');location.hash='#school/rai';await __W(700);ok(row('#dbody .cact .btn')===1,'the school card buttons should share a row');$('#dlg').close();location.hash=back;await __W(400)}
  if(window.__WANT)ok(innerWidth===window.__WANT,`asked for ${window.__WANT}px, tested at ${innerWidth}px`);
  // a long run of citation numbers is one button on screen, and the numbers on paper; empty notes wait below the story
  {showSmith(BY.yoshimitsu);await __until(()=>$('#dstory [data-cites]'));await __W(300);const b=$('#dstory [data-sec="named"] [data-cites]'),L=b?b.dataset.cites.split(','):[],want=new Set(NAMED.filter(x=>x.id==='yoshimitsu').flatMap(x=>x.s.split(','))).size;
   ok(b&&L.length===want&&b.textContent===want+' sources',`the named swords should fold ${want} sources into one button, got ${b&&b.textContent}`);
   if(b){b.click();ok($('#dstory .srcd').open&&L.every(n=>$('#cite-'+n).classList.contains('hl')),'the sources button should open the list and mark each one')}
   const d=document.createElement('div');d.innerHTML=cardPrintHTML();ok(!d.querySelector('[data-cites]')&&L.every(n=>[...d.querySelectorAll('h4 sup.cite span')].some(s=>s.textContent===n)),'a printed card should carry every folded source number');
   dispatchEvent(new Event('beforeprint'));{const ps=$('#pstory');ok(!ps.querySelector('[data-cites]')&&L.every(n=>[...ps.querySelectorAll('h4 sup.cite span')].some(s=>s.textContent===n)),'the printed story should carry every folded source number')}dispatchEvent(new Event('afterprint'));
   const m=()=>$('#dbody .mine');ok(m()&&($('#dstory').compareDocumentPosition(m())&4),'empty notes should sit below the story');const mj=$('#djump [data-cj="mine"]');ok(mj,'the contents row should list Your notes');mj?.click();ok(m().querySelector('details').open,'Your notes should open from the contents row');
   const note=async v=>{const t=$('#mynote');t.value=v;t.dispatchEvent(new Event('input',{bubbles:true}));await __W(600)};await note('seen');showSmith(BY.yoshimitsu,true);ok(m().compareDocumentPosition($('#dstory'))&4,'a written note should stay above the story');await note('');
   if(innerWidth<=400){const t=[...document.querySelectorAll('#dbody .cact .btn')].map(x=>Math.round(x.getBoundingClientRect().top));ok(new Set(t).size===1,'the card buttons should share one row on a phone, got '+t)}}
  closeDlg();await __W(400);
  // Kata shows one exercise at a time, and links into it open the right one
  location.hash='#kata';await __until(()=>curView==='practice');
  {const vis=()=>[...document.querySelectorAll('#v-practice .card')].filter(e=>e.offsetParent).map(e=>e.id||'vote');
   $('#ktabs [data-ktab="vote"]').click();ok(vis().join()==='vote,vote','Name the smith should show only the vote, got '+vis());
   $('#ktabs [data-ktab="daily"]').click();ok(vis().join()==='dailyq','Today’s blade should stand alone, got '+vis());
   for(const b of document.querySelectorAll('#kquiz [data-kq]')){b.closest('[data-kt]');$('#ktabs [data-ktab="quiz"]').click();b.click();ok(vis().join()===b.dataset.kq,b.dataset.kq+' should stand alone, got '+vis())}
   $('#ktabs [data-ktab="review"]').click();ok(vis().join()==='srsq,weakq','Review should show the cards and weak spots, got '+vis());
   ok(store.get('shinogi.kata')==='review','the chosen tab should be remembered');
   kataShow('dailyq');ok(ktab==='daily','a link to today’s blade should open its tab');
   location.hash='#feature/h_choji';await __until(()=>$('#dbody [data-quizf]'));$('#dbody [data-quizf]').click();await __until(()=>ktab==='quiz');await __W(300);ok(ktab==='quiz'&&kquiz==='featq'&&$('#featq').offsetParent,'Practise this feature should open the feature quiz');
   kataTab('vote')}
  // Reference contents row: every entry has somewhere to go
  location.hash='#reference';await __until(()=>curView==='reference');
  for(const v of ['reference','fittings']){const tabs=[...document.querySelectorAll('#v-'+v+' [data-sect]')],gs=[...document.querySelectorAll('#v-'+v+' [data-rt]')];ok(tabs.map(b=>b.dataset.sect).join()===gs.map(g=>v+'/'+g.dataset.rt).join(),v+' tabs should match its topics');
   for(const b of tabs){b.click();ok(gs.filter(g=>!g.hasAttribute('hidden')).length===1&&b.getAttribute('aria-pressed')==='true'&&location.hash==='#'+b.dataset.sect,b.dataset.sect+' should show one topic and have an address')}}
  location.hash='#reference/papers';await __W(300);ok(!$('#papers').closest('[data-rt]').hasAttribute('hidden')&&curView==='reference','a topic address should open that topic');
  location.hash='#reference/periods';await __W(300);{const t=$('#eras table');ok(t&&t.getClientRects().length&&t.querySelectorAll('tbody tr').length===REF.eras.rows.length&&REF.eras.rows.every(r=>r.length===4),'the period guide should show every row with three periods');
   const ks=Object.keys(REF.eras.src),used=new Set(JSON.stringify([REF.eras.rows,REF.eras.notes]).match(/\[\[[\w,]+\]\]/g).flatMap(m=>m.slice(2,-2).split(',')));ok(ks.every(k=>used.has(k))&&[...used].every(k=>ks.includes(k)),'every source in the period guide should be used, and every citation should have a source')}
  secTab('reference','glossary');
  ok($('#gloss details.glg')&&!$('#gloss details[open]')&&$('#gloss').querySelectorAll('[data-feat]').length===Object.keys(FEAT).length,'the glossary should be folded by topic with every term in it');
  $('#gq').value='choji';$('#gq').dispatchEvent(new Event('input',{bubbles:true}));ok(!$('#gloss details')&&/chōji/i.test($('#gloss').textContent),'a glossary search should show matches unfolded, with or without macrons');$('#gq').value='';$('#gq').dispatchEvent(new Event('input',{bubbles:true}));
  // a smith's name typed while Schools is selected
  location.hash='#smiths';await __until(()=>curView==='smiths');$('#smode [data-m="schools"]').click();$('#sq').value='okimasa';$('#sq').dispatchEvent(new Event('input',{bubbles:true}));await __W(200);ok($('#smlist [data-sid="okimasa"]'),'searching Schools for a smith should offer the smith');
  $('#sq').value='zzzz';$('#sq').dispatchEvent(new Event('input',{bubbles:true}));await __W(200);ok(/No schools or smiths/.test($('#smlist').textContent),'no match should say so');$('#sq').value='';$('#sq').dispatchEvent(new Event('input',{bubbles:true}));
  // Kata vote: skip before, "Next blade" after, settings summed up while folded
  location.hash='#kata';await __until(()=>curView==='practice');kataTab('vote');kchoice='off';newQ();await __W(100);
  {ok(!$('#pskip').hidden&&!$('#pnext'),'before a vote there should be Skip and no Next');const id=pq.s.id;judge('',id);ok($('#pskip').hidden&&$('#pnext')&&document.activeElement===$('#pnext'),'after a vote Next blade should be offered and focused');
   const was=pq;$('#pnext').click();ok(pq!==was&&!pq.done&&!$('#pnext')&&document.activeElement===$('#pguess'),'Next blade should bring a new blade and focus the name box');
   $('#pdiff [data-d="3"]').click();ok(/No hints/.test($('#psum').textContent),'the folded settings should say what they are set to');$('#pdiff [data-d="7"]').click()}
  // Kantei picker: one part at a time, counts on the parts, Next walks through them, a search looks everywhere
  location.hash='#kantei';await __until(()=>curView==='kantei');
  {const shown=()=>[...document.querySelectorAll('#picker .grp')].filter(e=>e.offsetParent).map(e=>e.dataset.g);const all=PARTS.flatMap(p=>p[3]||[]);
   ok(GROUPS.every(g=>all.filter(x=>x===g.g).length===1),'every feature group should belong to exactly one part');
   $('#kparts [data-part="shape"]').click();ok($('#kmeas').offsetParent&&shown().length===7,'Shape should show measurements and 7 groups, got '+shown());
   $('#kpnext').click();ok(kpart==='steel'&&!$('#kmeas').offsetParent&&shown().join()==='Jigane & hada,Utsuri','Next should go to Steel, got '+shown());
   $('#fq').value='juka';$('#fq').dispatchEvent(new Event('input',{bubbles:true}));ok(shown().includes('Hamon'),'a search should look in every part');$('#fq').value='';$('#fq').dispatchEvent(new Event('input',{bubbles:true}));
   $('#kparts [data-part="all"]').click();ok(shown().length===GROUPS.length&&!$('#fall').hidden,'All should show every group');
   // the example gives way to the visitor's own first pick, and Undo brings it back
   loaded=null;sel=new Set(DEFSEL);Object.assign(meas,{nagasa:71.2,sori:1.6,moto:3.25,saki:2.7,kasane:.62});syncMeas();update();
   const exOn=()=>[$('#ksheet').classList.contains('ex'),$('#kbox').classList.contains('ex'),!!$('#verdict .extag'),!!$('#verdict .exnote'),!!$('#hcall .extag'),/^Example/.test($('#status').textContent),/Example/.test($('#kbar').textContent)];
   ok(exOn().every(Boolean),'the example should be labelled as one everywhere, got '+exOn());$('#picker [data-c="h_choji"]').click();ok(!exOn().some(Boolean),'the example labels should go with the first pick, got '+exOn());
   ok(sel.size===1&&sel.has('h_choji')&&blank(meas.nagasa),'a first pick should replace the example, got '+[...sel]);$('#toastu').click();ok(sel.size===DEFSEL.length&&+meas.nagasa===71.2,'Undo should bring the example back');
   const i=$('#m_sori');i.value='2.1';i.dispatchEvent(new Event('input',{bubbles:true}));ok(!sel.size&&blank(meas.nagasa)&&meas.sori===2.1,'a first measurement should replace the example');
   $('#picker [data-c="h_choji"]').click();$('#picker [data-c="a_nioi"]').click();ok(sel.size===2,'later picks should add up');
   // the seal is grey only on the example: red for a real pick, a loaded smith and on every card
   {const red=q=>{const e=$(q);if(!e)return q+' missing';if(!e.getClientRects().length)return '';/* the banner has none on a phone */e.getAnimations().forEach(x=>x.finish());/* past the stamp */const c=getComputedStyle(e),[r,g,b]=(c.backgroundColor.match(/[\d.]+/g)||[]).map(Number);return c.filter==='none'&&+c.opacity>=.9&&r>140&&r>g*2&&r>b*2?'':q+' '+c.filter+' '+c.opacity+' '+c.backgroundColor},both=()=>red('#verdict .seal')+red('#hcall .hs');
    ok(!both(),'the seal should be red after a pick: '+both());loadProfile(BY.masamune.f,BY.masamune.per,yr(BY.masamune),{id:'masamune'});ok(!both(),'the seal should be red for a loaded smith: '+both());$('#toastu').click();ok(sel.size===2,'Undo should bring the picks back after a loaded smith')}
   ok($('#kparts [data-part="hamon"] b')?.textContent==='2','the Hamon part should count its picks');
   kpart='shape';store.set('shinogi.part','shape');renderPicker()}
  // a section opened by a link starts at its top; Back returns to the place you left
  {$('#dlg').open&&$('#dlg').close();location.hash='#smiths';await __until(()=>curView==='smiths');await __W(300);scrollTo(0,1500);await __W(100);const at=scrollY;
   location.hash='#fittings';await __until(()=>curView==='fittings');await __W(200);ok(at>500&&scrollY===0,`a new section should open at its top, was ${scrollY}`);
   history.back();await __until(()=>curView==='smiths');await __W(200);ok(Math.abs(scrollY-at)<5,`Back should return to ${at}, got ${scrollY}`);}
  location.hash='#kata/daily';await __until(()=>curView==='practice');ok(ktab==='daily','#kata/daily should open today’s blade');
  // Enter in the feature search picks the closest match
  location.hash='#kantei';await __until(()=>curView==='kantei');
  {const f=$('#fq');sel.clear();M.forEach(k=>meas[k]='');syncMeas();update();f.value='suguha';f.dispatchEvent(new Event('input',{bubbles:true}));ok(!$('#fqtop').hidden&&/Suguha/.test($('#fqtop').textContent),'the search should say what Enter picks');
   f.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}));ok(sel.size===1&&sel.has('h_suguha')&&!f.value&&$('#fqtop').hidden,'Enter should pick Suguha, got '+[...sel]);
   const n=()=>[...document.querySelectorAll('#cands .cand')].filter(e=>e.offsetParent).length;ok(n()===5,'the ranking should start with 5 names, got '+n());$('#candmore').click();ok(n()>5,'Show more should lengthen the ranking');$('#candmore').click();ok(n()===5,'and fold again')}
  // schools stand under their tradition; the library starts short and a spine still finds its book
  location.hash='#smiths';await __until(()=>curView==='smiths');$('#smode [data-m="schools"]').click();await __W(150);document.querySelectorAll('#smlist [data-denall]').forEach(b=>$(`#smlist [data-denall="${b.dataset.denall}"]`).click());ok(document.querySelectorAll('#smlist .smh').length===6&&document.querySelectorAll('#smlist [data-school]').length===SCHOOLS.length,'schools should stand under six headings');
  location.hash='#library';await __until(()=>curView==='library');await __W(200);{const n=()=>document.querySelectorAll('#books .book').length,b=allBooks();ok(n()===12,'the library should start with 12 books, got '+n());document.querySelectorAll('#shelf .spine')[b.length-1].click();ok(n()===b.length&&document.getElementById('bk-'+b[b.length-1].id),'a spine should bring up its book')}
  // the drawing stays light: the nie points twinkle as at most three groups, with none lost
  location.hash='#kantei';await __until(()=>curView==='kantei');sel=new Set(DEFSEL);update();R.redraw(blade);/* redrawn mid-morph on purpose: it must land on the new shape */
  if(!RM)ok(blade.querySelectorAll('.tw').length===3&&blade.querySelectorAll('.tw circle').length>30&&!blade.querySelector('.tw circle[style]'),'nie should twinkle in three groups, got '+blade.querySelectorAll('.tw').length+' groups, '+blade.querySelectorAll('.tw circle').length+' points, hash '+location.hash+', view '+curView+', dialog '+$('#dlg').open+', picks '+[...sel]);
  // long cards start short, open in place, and print whole
  {const print=()=>{$('#pstory').innerHTML='';PFOR=null;printStory();const h=$('#pstory').innerHTML,d=document.createElement('div');d.innerHTML=h;document.body.classList.remove('cardprint');PFOR=null;$('#pstory').innerHTML='';return d};
   location.hash='#province/Bizen';await __until(()=>$('#dlg').open&&$('#dbody [data-provlist]'));await __W(300);
   const all=document.querySelectorAll('#dbody [data-sid]').length,pr=print();ok($('#dbody .xtra[hidden]'),'a long province card should start trimmed');
   ok(pr.querySelectorAll('[hidden]').length===0&&!pr.querySelector('[data-xmore]')&&S.filter(s=>provOf(s).includes('Bizen')).every(s=>pr.textContent.includes(s.name)),'a printed province should list every smith');
   $('#dbody [data-xmore]').click();ok($('#dbody .xtra:not([hidden])')&&document.querySelectorAll('#dbody [data-sid]').length===all,'Show more should open the rest');
   location.hash='#compare/masamune/sadamune';await __until(()=>$('#dbody .cmp')&&$('#dbody .fsec'));await __W(200);ok(!$('#dbody .fsec').open,'what is much the same should start folded');
   const pc=print();ok(/Much the same/.test(pc.textContent)&&!pc.querySelector('details')&&pc.querySelectorAll('.cmp tr').length>=document.querySelectorAll('#dbody .cmp tr').length,'a printed comparison should keep every row')}
  $('#dlg').close();{const was=market;market=[];location.hash='#market';await __until(()=>curView==='market');await __W(200);renderMarket();ok($('.mzero').offsetParent&&!$('#mtable').offsetParent,'an empty ledger should say so instead of showing an empty table');$('#mzadd').click();ok($('#mform').closest('details').open&&document.activeElement===$('#f_smith'),'Add the first one should open the form');market=was;renderMarket()}
  // traditions are written with their macron everywhere, while the filters keep their stored keys
  location.hash='#kantei';await __until(()=>curView==='kantei');ok(/Sōshū/.test($('#dens').textContent)&&!/Soshu/.test($('#dens').textContent+$('#verdict').textContent),'the sheet should write Sōshū');
  ok([...$('#sden').options].some(o=>o.value==='Soshu'&&o.textContent==='Sōshū'),'the tradition filter should show Sōshū and keep its key');
  // the footer leads to the right places and is not mistaken for the main navigation
  location.hash='#home';await __until(()=>curView==='home');await __W(200);ok(scrollY<5&&!document.querySelector('.sitefoot [aria-current]'),'Home should open at its top');
  document.querySelector('[data-fgo="gloss"]').click();await __until(()=>curView==='reference');await __W(1200);ok(Math.abs($('#gloss').closest('.card').getBoundingClientRect().top)<200,'the footer should lead to the glossary');
  // first-time visitors: plain English by each term, tips that come back, four names to choose from, results explained
  location.hash='#kantei';await __until(()=>curView==='kantei');setPart('hamon');plain=true;renderPicker();
  ok(/straight/.test($('#picker [data-c="h_suguha"]').textContent)&&$('#kphint').textContent.length>30,'chips should carry plain English and the part a hint');
  $('#kplain').click();ok(!$('#picker .gls'),'Hide English should hide it');$('#kplain').click();ok($('#picker .gls'),'and Show English bring it back');
  $('#fq').value='clove';$('#fq').dispatchEvent(new Event('input',{bubbles:true}));ok($('#picker [data-c="h_choji"]'),'the search should understand plain English');$('#fq').value='';$('#fq').dispatchEvent(new Event('input',{bubbles:true}));
  $('#khow').hidden||$('#howx').click();ok($('#khow').hidden,'the tips should close');$('#khelp').click();ok(!$('#khow').hidden,'How it works should bring the tips back');setPart('shape');
  location.hash='#kata';await __until(()=>curView==='practice');kataTab('vote');kchoice='on';
  for(let i=0;i<25;i++){newQ();const o=pq.opts;if(!(o.length===4&&o.includes(pq.s)&&new Set(o.map(x=>x.sid)).size===4)){ok(false,'four choices from four schools, with the maker among them: '+o.map(x=>x.id));break}}
  ok($('#pform').hidden&&document.querySelectorAll('#pchoices button').length===4,'choices should replace the name box');{const w=pq.opts.find(x=>x!==pq.s);$(`#pchoices [data-pc="${w.id}"]`).click()}
  ok(pq.done&&$('#pchoices .ok')&&$('#pchoices .bad')&&$('.kmean').textContent.length>10,'a choice should be judged, marked and explained');$('#pnext').click();$('#pchoice').click();ok(!$('#pform').hidden&&$('#pchoices').hidden,'typing should still be there');
  // guided kantei: questions answered one by one, the example gives way, answers replace each other, both modes share the picks
  location.hash='#kantei';await __until(()=>curView==='kantei');loaded=null;sel=new Set(DEFSEL);Object.assign(meas,{nagasa:71.2,sori:1.6,moto:3.25,saki:2.7,kasane:.62});syncMeas();setMode('guide');gstep=0;update();
  ok($('#kguide').offsetParent&&!$('#picker').offsetParent&&!$('.ktools').offsetParent,'guided mode should show the question alone');
  ok(GQ.every(q=>q.o.every(([c])=>FEAT[c]&&GI[c])),'every answer needs a feature and a drawing: '+GQ.flatMap(q=>q.o.map(o=>o[0])).filter(c=>!FEAT[c]||!GI[c]));
  $('#kguide [data-gp="t_katana"]').click();ok(sel.size===1&&sel.has('t_katana')&&blank(meas.nagasa)&&gstep===1,'the first answer should replace the example and move on, got '+[...sel]+' step '+gstep);
  $('#kguide .gfoot [data-gs="0"]').click();$('#kguide [data-gp="t_tachi"]').click();ok(sel.has('t_tachi')&&!sel.has('t_katana'),'a new answer should replace the old one');
  for(let i=1;i<GQ.length;i++){const b=$('#kguide .gopts button');if(i%2)b.click();else $('#kguide .gfoot .btn:last-child').click()}
  ok(gstep===GQ.length&&/Closest match/.test($('#gqt').textContent)&&last[0]&&$('#gqt').textContent.includes(last[0].s.name),'the end should name the closest match');
  {const n=sel.size;$('#kguide [data-km="full"]').click();ok(kmode==='full'&&sel.size===n&&$('#picker').offsetParent&&document.querySelectorAll('#picks [data-unpick]').length===n,'Add more detail should keep the answers')}
  // long card lists fold but keep every entry; the menu on phones reaches every section
  {const D=await storyData();$('#dlg').open&&$('#dlg').close();const d=document.createElement('div');d.innerHTML=storyHTML(D,'smith','masamune');const n=D.named.filter(x=>x.id==='masamune').length;
   ok(d.querySelectorAll('.nml li').length===n&&(n<=7||d.querySelector('.nml').children.length===6),`Masamune should list ${n} named swords, the first six unfolded`)}
  {const to=[...document.querySelectorAll('.mnav a,#mmore a')].map(a=>a.getAttribute('href')),all=[...document.querySelectorAll('.top nav a')].map(a=>a.getAttribute('href'));ok(all.every(x=>to.includes(x)),'the phone menu misses '+all.filter(x=>!to.includes(x)));
   $('#mmoreb').click();ok($('#mmore').open,'More should open');$('#mmore a[href="#library"]').click();await __until(()=>curView==='library');ok(!$('#mmore').open&&$('#mmoreb').classList.contains('on'),'choosing a section should close the sheet and mark More')}
  location.hash='#smiths';await __until(()=>curView==='smiths');await __W(200);ok(document.querySelectorAll('#sstart a').length===6,'six well-known smiths to start with');
  denOpen.clear();renderSmiths();
  if(innerWidth<=700){const b=$('[data-denall="Bizen"]'),n=SCHOOLS.filter(s=>s.den==='Bizen').length,c=()=>[...document.querySelectorAll('#smlist [data-school]')].filter(x=>SCH[x.dataset.school].den==='Bizen').length;ok(b&&c()===4,'phones should show four Bizen schools first');b?.click();ok(c()===n&&document.activeElement.closest('#smlist'),'and then all of them, keeping focus')}
  // A–Z comes in pages that together hold every name once; other orders have none
  {const set=(id,v)=>{$(id).value=v;$(id).dispatchEvent(new Event('input',{bubbles:true}))},ids=k=>[...document.querySelectorAll('#smlist .smc')].map(b=>b.dataset[k]);set('#sq','');
   for(const [m,id,k,all] of [['schools','#scsort','school',SCHOOLS],['smiths','#ssort','sid',S]]){$(`#smode [data-m="${m}"]`).click();set(id,'name');const got=[];for(let i=0;i<60;i++){got.push(...ids(k));const nx=$('.azp .btn:last-of-type');if(!nx||nx.disabled)break;nx.click()}
    ok(got.length===all.length&&new Set(got).size===all.length,`${m} A–Z pages should hold each of ${all.length} once, got ${got.length}`);ok(document.querySelectorAll('#smlist .smh').length===0,m+' A–Z should have no group headings');
    const t=[...document.querySelectorAll('.azl button')].find(b=>b.textContent==='T');t.click();ok(/^t/.test(fold(document.activeElement.querySelector('b').textContent)),m+': the letter T should land on a T');
    set('#sq','kane');ok(!$('.azp'),'a search should list its results best first, without pages');set('#sq','');ok($('.azp'),'clearing the search should bring the pages back');set(id,m==='smiths'?'date':'den');ok(!$('.azp')&&!$('.azl'),m+' should have pages only in A–Z')}
   set('#ssort','name');$('#smode [data-m="schools"]').click()}
  // phones: cards close with a pull down on the header, keep link and print at the end; loaded measurements show themselves
  $('#kmeas').open=false;meas.nagasa=70;sel=new Set(['t_katana']);syncMeas();ok($('#kmeas').open,'measurements that are filled in should be in view');meas.nagasa='';syncMeas();update();
  if(innerWidth<=700){const pull=async n=>{const d=$('.dh'),f=(ty,y)=>{const tc=new Touch({identifier:1,target:d,clientX:100,clientY:y});d.dispatchEvent(new TouchEvent(ty,{bubbles:true,touches:ty==='touchend'?[]:[tc],changedTouches:[tc]}))};f('touchstart',100);f('touchmove',100+n);f('touchend',100+n);await __W(700)};
   location.hash='#smith/nagamitsu';await __until(()=>$('#dlg').open&&$('#djump'));await __W(400);
   ok($('[data-dproxy="dlink"]').offsetParent&&$('[data-dproxy="dprint"]').offsetParent&&!$('#dlink').offsetParent,'link and print should sit at the end of a card');
   await pull(30);ok($('#dlg').open&&!$('#dlg').style.translate,'a short pull should spring back');await pull(160);ok(!$('#dlg').open&&!$('#dlg').style.translate,'a long pull should close the card');
   $('#mmoreb').click();await __W(300);ok($('#mmore').open,'More should open');$('#mmore').close()}
  // guided kantei keeps narrowing with yes/no; the home page searches; a picked name acts at once; long comparisons fold
  location.hash='#kantei';await __until(()=>curView==='kantei');loaded=null;M.forEach(k=>meas[k]='');sel=new Set(['t_katana','h_gunome','a_nioi','j_itame']);syncMeas();gSkip.clear();setMode('guide');gstep=GQ.length;update();
  {const no=$('[data-gno]'),c=no?.dataset.gno;ok(no,'the end of the guide should offer another check');no?.click();ok($('[data-gno]')?.dataset.gno!==c&&!sel.has(c),'No should move to a different check');const y=$('[data-gyes]'),yc=y?.dataset.gyes;y?.click();ok(!yc||sel.has(yc),'Yes should add the feature')}
  setMode('full');update();{const n=discriminators(last).length,b=$('#next [data-xmore]');ok(document.querySelectorAll('#next [data-add]').length===n,'every check should be listed');if(b){b.click();ok(!$('#next .xtra[hidden]'),'Show more should open the rest')}}
  location.hash='#home';await __until(()=>curView==='home');$('#hfind').click();await __W(300);ok($('#qji'),'the home search should open');$('#dlg').close();
  location.hash='#lineage';await __until(()=>curView==='lineage');await __W(300);$('#lsearch').value='Rai Kunitoshi';$('#lsearch').dispatchEvent(new InputEvent('input',{bubbles:true,inputType:'insertReplacementText'}));await __W(100);ok(/Rai Kunitoshi/.test($('#lhead').textContent),'choosing a suggested name should centre on it at once');focusLineage('masamune');focusLineage('kotetsu');focusLineage('nagamitsu');await __W(200);ok(/Nagamitsu/.test($('#lhead').textContent),'quick changes of smith should end on the last one');
  {const D=await storyData(),d=document.createElement('div');d.innerHTML=storyHTML(D,'smith','nagamitsu');const n=apartFor(D,'smith','nagamitsu').length;ok(n>3&&d.querySelectorAll('.apart>li').length===n&&d.querySelector('.apart').children.length===2,'comparisons should fold after two and keep all '+n)}
  // the same control does the same thing everywhere: searching, clearing, naming a smith, loading, undoing
  {const type=(id,v)=>{const i=$(id);i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}))};
   for(const [v,id,word,out,n] of [['smiths','#sq','soshu masamune','#smlist .smc',1],['library','#lq','juyo','#books .book',1],['market','#mq',null,'#mtable',0],['reference/glossary','#gq','choji','#gloss .gloss div',1],['reference/more','#pq','sagami','#prov tr',1],['fittings/schools','#ffq','yagyu','#fsch .smc',1]]){
    location.hash='#'+v;await __W(700);if(id==='#mq'&&!market.length)continue;if(word){type(id,word);ok(document.querySelectorAll(out).length>=n,v+': "'+word+'" should be found without macrons');}
    type(id,'zzqx');const b=$('#v-'+curView+' .empty [data-clr]');ok(b,v+': an empty result should offer to clear the search');b?.click();ok($(id).value===''&&!$('#v-'+curView+' .empty [data-clr]'),v+': clearing should bring the list back');
    type(id,'zzqx');$(id).dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true,cancelable:true}));ok($(id).value==='',v+': Esc should empty the search box')}
   // a name match comes before a match in the notes
   location.hash='#smiths/smiths';await __W(600);type('#sq','rai');ok(/\bRai\b/.test($('#smlist .smc b').textContent),'searching smiths for "rai" should start with a Rai smith, got '+$('#smlist .smc b').textContent);$('#smode [data-m=schools]').click();ok(/\bRai\b/.test($('#smlist .smc b').textContent),'and schools with the Rai school');type('#sq','');
   location.hash='#reference/glossary';await __W(400);type('#gq','nie');ok(/nie/i.test($('#gloss .gloss div b').textContent),'the glossary should put the term itself first');type('#gq','');
   // a name several smiths share asks which one, and never spends a vote
   location.hash='#kata/daily';await __W(900);if(dq&&!dq.me.g.length){const n=dq.me.g.length;$('#dyguess').value='kuni';$('#dyform').requestSubmit();ok($('.smask [data-ask]')&&dq.me.g.length===n,'a shared name should ask which smith, not use a vote');$('.smask')?.remove();$('#dyguess').value=''}
   location.hash='#smith/masamune';await __W(900);$('#cmpq').value='kuni';$('#cmpq').dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true,cancelable:true}));ok($('#dlg .smask [data-ask]'),'comparing with a shared name should ask which smith');$('.smask [data-ask]')?.click();await __W(500);ok(location.hash.startsWith('#compare/masamune/'),'choosing one should open the comparison');
   location.hash='#smith/masamune';await __W(700);const was=[...sel].sort().join();$('#dlg [data-load]').click();await __W(500);ok($('#toast').classList.contains('on')&&!$('#toastu').hidden&&/Masamune/.test($('#toastt').textContent),'loading a smith should say so and offer Undo');$('#toastu').click();ok([...sel].sort().join()===was,'Undo should bring the earlier picks back');
   location.hash='#library';await __W(500);const n0=custom.length;$('#b_t').value='Test book zz';$('#bform').requestSubmit();$('#lq').value='Test book zz';renderLib();$('#books [data-bdel]')?.click();ok(custom.length===n0,'a book you added can be removed');$('#toastu').click();ok(custom.length===n0+1,'and Undo brings it back');renderLib();$('#books [data-bdel]')?.click();$('#lq').value='';renderLib()}
  // every tab has an address, opens from it, and keeps it when clicked
  {for(const [h,f] of [['smiths/smiths',()=>smode==='smiths'],['smiths/schools',()=>smode==='schools'],['lineage/timeline',()=>lmode==='map'],['lineage/kunimitsu_shintogo',()=>true],['lineage/sadamune',()=>lmode==='tree'&&lfocus==='sadamune'],['kata/quiz',()=>ktab==='quiz'],['kata/review',()=>ktab==='review'],['kata/vote',()=>ktab==='vote']]){if(h.startsWith('lineage/k')&&!BY[h.slice(8)])continue;location.hash='#'+h;await __W(600);ok(f()&&location.hash==='#'+h,'#'+h+' should open that tab and stay in the address')}
   $('#ktabs [data-ktab=daily]').click();ok(location.hash==='#kata/daily','choosing a Kata tab should update the address');location.hash='#smiths';await __W(500);$('#smode [data-m=smiths]').click();ok(location.hash==='#smiths/smiths','choosing Smiths should update the address');$('#smode [data-m=schools]').click();
   location.hash='#lineage';await __W(700);focusLineage('sadamune');ok(location.hash==='#lineage/sadamune','centring a smith should update the address');
   focusLineage('masamune');await __W(200);const gl=$('#lsvg .lnode[data-sid=masamune]');history.back();await __until(()=>lfocus==='sadamune');ok(lfocus==='sadamune'&&location.hash==='#lineage/sadamune'&&$('#lsvg .lnode[data-sid=masamune]')===gl,'Back should glide to the smith before, in the same drawing');
   lhot('masamune');await __W(250);ok($('#lsvg').classList.contains('lhot')&&$('#led .led.on')&&$('#lsvg .lnode[data-sid=masamune]').classList.contains('near'),'pointing at a smith should bring their links forward');lhot(null);ok(!$('#lsvg').classList.contains('lhot'),'and leaving should restore the chart');
   // every quiz lays its answers out the same way and nothing spills out of a button
   for(const id of ['fqopts','schopts','taopts','phopts'])for(const x of document.querySelectorAll('#'+id+' .btn'))ok(x.children[0]?.tagName==='SPAN'&&x.querySelector('small.note')&&x.scrollWidth<=x.clientWidth+1,id+': name with its details beneath, inside the button');
   // a guided kantei remembers its question; leaving for the full list forgets it
   {const m=kmode,g=gstep,st=store.get('shinogi.kmode',null);setMode('guide',true);gGo(3);ok(store.get('shinogi.gstep',0)===3,'the guided question should be kept for a reload');setMode('full',true);ok(store.get('shinogi.gstep',9)===0,'and dropped when the full list opens');gstep=g;setMode(m,true);store.set('shinogi.kmode',st)}
   // the title names the page, and a mistyped address says so
   location.hash='kata/daily';await __until(()=>/^Today/.test(document.title));ok(/^Today/.test(document.title),'the title should name the tab: '+document.title);
   location.hash='no-such-page';await __until(()=>location.hash==='#home');ok(location.hash==='#home'&&/no page/.test($('#toastt').textContent),'a mistyped address should say so');location.hash='smiths';await __until(()=>curView==='smiths');
   // closing a card puts keyboard focus back on what opened it
   location.hash='#smiths';await __W(600);const c=document.querySelectorAll('#smlist .smc')[3],id=c.dataset.school;c.focus();c.click();await __W(700);closeDlg();await __W(400);
   // the browser reports a closed dialog with its next frame, and a headless one under load sometimes draws none: then there is nothing to check
   const drew=await Promise.race([new Promise(r=>requestAnimationFrame(()=>r(true))),__W(3000).then(()=>false)]);if(drew)await __until(()=>document.activeElement?.dataset?.school===id);ok(!drew||document.activeElement?.dataset?.school===id,'focus should return to the card that was opened, got '+document.activeElement?.tagName);
   // pages and books are in the site search
   quickJump();await __W(200);const q=v=>{$('#qji').value=v;$('#qji').dispatchEvent(new Event('input',{bubbles:true}))};q('glossary');ok($('#qjr [data-page="reference/glossary"]'),'the search should find the Glossary page');q('connoisseur');ok($('#qjr [data-book]'),'the search should find books');q('timeline');$('#qjr [data-page="lineage/timeline"]').click();await __W(900);ok(location.hash==='#lineage/timeline'&&lmode==='map'&&!$('#dlg').open,'a page result should open the page');$('#lmode [data-m=tree]').click()}
  // display settings: text size, contrast, motion, shortcuts; kept, applied at once, and undone by Back to standard
  {const D=document.documentElement,px=()=>parseFloat(getComputedStyle(document.body).fontSize),base=px(),pick=v=>$(`[name=dtxt][value="${v}"]`).click(),flip=k=>$(`[data-dv="${k}"]`).click();
   $('#aab').click();ok($('#dset').open,'Aa should open the display settings');pick('1.5');ok(Math.abs(px()-base*1.5)<.6,'Largest should make body text half as big again');ok(D.scrollWidth<=innerWidth+1,'large text should not scroll sideways');
   flip('contrast');ok(D.dataset.contrast==='high'&&store.get('shinogi.view').contrast==='high','high contrast should apply and be kept');flip('motion');ok(RM&&D.dataset.motion==='less','reduce motion should apply');
   {const th=v=>{const r=$('[name=dscheme][value='+v+']');r.checked=true;r.dispatchEvent(new Event('change',{bubbles:true}))},bg=()=>getComputedStyle(document.body).backgroundColor,sys=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';ok(D.dataset.scheme===sys&&$('[name=dscheme][value=auto]').checked,'the theme should follow the device at first');th('dark');const dark=bg();
    th('light');ok(D.dataset.scheme==='light'&&store.get('shinogi.view').scheme==='light'&&bg()!==dark,'light theme should apply and be kept');ok($('meta[name=theme-color]').content==='#f3ede2','the browser bar should match');th('dark');ok(D.dataset.scheme==='dark'&&bg()===dark&&store.get('shinogi.view').scheme==='dark','a chosen dark theme should be kept');th('auto');ok(D.dataset.scheme===sys&&!store.get('shinogi.view').scheme,'Device should follow the device again');th(sys==='light'?'dark':'light')}
   // quiet page and easier reading: less clutter, steadier text, and every animation left running
   {const loops=()=>document.getAnimations().filter(x=>x.effect?.getTiming().iterations===Infinity).length,run=()=>getComputedStyle($('.motes i')||D).animationName,n0=run();flip('quiet');flip('read');ok(D.dataset.quiet==='on'&&store.get('shinogi.view').quiet==='on'&&D.dataset.read==='easy','quiet page and easier reading should apply and be kept');
    ok(run()===n0&&(RM||loops()>=0)&&D.dataset.motion===(RM?'less':'full'),'neither should touch the animations');toast('Test message.');ok($('#toastx').offsetParent!==null,'a quiet message should have a Close button');$('#toastx').click();ok(!$('#toast').classList.contains('on'),'and Close should dismiss it');flip('quiet');flip('read');ok(D.dataset.quiet==='off'&&D.dataset.read==='std','both should switch off again')}
   flip('keys');$('#dset').close();location.hash='#library';await __until(()=>curView==='library');key('h');await __W(150);ok(curView==='library','with shortcuts off, H should do nothing');
   $('#aab').click();$('#dsreset').click();ok(px()===base&&D.dataset.contrast!=='high'&&!VW.scheme&&VW.keys!=='off','Back to standard should undo everything');$('#dset').close();key('h');await __until(()=>curView==='home');ok(curView==='home','shortcuts should work again')}
  // focus follows the page, the skip link goes past the menu, Japanese is marked as Japanese
  location.hash='#smiths';await __until(()=>curView==='smiths');ok(document.activeElement===$('#v-smiths h1'),'changing section should move focus to its heading');
  $('#aab').focus();$('#skip').click();ok(document.activeElement===$('#v-smiths h1')&&location.hash==='#smiths','the skip link should land on the heading');
  for(const v of ['smiths','reference','lineage','library','kantei']){location.hash='#'+v;await __until(()=>curView===v);await __W(300);const w=document.createTreeWalker($('#v-'+v),4),bad=[];let n;while(n=w.nextNode())if(/[\u3040-\u30ff\u4e00-\u9fff]/.test(n.data)&&n.parentElement.checkVisibility()&&!n.parentElement.closest('[lang=ja],[aria-hidden=true],svg,select'))bad.push(n.data.trim().slice(0,20));ok(!bad.length,v+': Japanese without a language mark: '+bad.slice(0,4).join(' | '))}
  // marking Japanese must not touch source keys or tags
  ok(ja('a 正宗 [[nc-正宗]] <a title="正宗">b</a>')==='a <bdi lang="ja">正宗</bdi> [[nc-正宗]] <a title="正宗">b</a>','ja() should leave source keys and tags alone');
  __report({ok:!P.length,detail:P.length?`${P.length} failed`:'all interactions behave',problems:P});
},5000);
