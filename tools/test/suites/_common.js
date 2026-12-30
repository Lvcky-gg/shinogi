/* shared by every suite: runs inside the app's main block */
const __ERR=[];addEventListener('error',e=>__ERR.push(e.message));addEventListener('unhandledrejection',e=>__ERR.push('promise: '+(e.reason&&e.reason.message||e.reason)));
const __W=ms=>new Promise(r=>setTimeout(r,ms));
/* wait until fn() gives something truthy (or the time runs out), instead of guessing a delay */
const __until=async(fn,ms=9000)=>{const t=Date.now();let v;while(!(v=fn())&&Date.now()-t<ms)await __W(25);return v};
function __report(o){if(__ERR.length){o.ok=false;o.problems=[...(o.problems||[]),...__ERR.map(e=>'page error: '+e)]}const t='RESULT '+JSON.stringify(o);document.title=t;
  /* at phone width the page runs in a frame (see run.py); hand the result to the page around it */
  if(parent!==window)parent.postMessage(t,'*');
  /* the app retitles the tab as views open; keep the result where run.py reads it */
  Object.defineProperty(document,'title',{configurable:true,get:()=>t,set:()=>{}})}
function __run(fn,delay){setTimeout(async()=>{try{await fn()}catch(e){__report({ok:false,detail:'threw: '+e.message,problems:[String(e.stack||'').split('\n').slice(0,3).join(' ')]})}},delay||4500)}

/* a long suite is split over several browsers: __mine() is true for the items this one should check */
const [__SI,__SN]=window.__SHARD||[0,1];let __sc=0;const __mine=()=>__sc++%__SN===__SI;
