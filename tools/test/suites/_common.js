/* shared by every suite: runs inside the app's main block */
const __ERR=[];addEventListener('error',e=>__ERR.push(e.message));addEventListener('unhandledrejection',e=>__ERR.push('promise: '+(e.reason&&e.reason.message||e.reason)));
const __W=ms=>new Promise(r=>setTimeout(r,ms));
function __report(o){if(__ERR.length){o.ok=false;o.problems=[...(o.problems||[]),...__ERR.map(e=>'page error: '+e)]}document.title='RESULT '+JSON.stringify(o)}
function __run(fn,delay){setTimeout(async()=>{try{await fn()}catch(e){__report({ok:false,detail:'threw: '+e.message,problems:[String(e.stack||'').split('\n').slice(0,3).join(' ')]})}},delay||4500)}
