#!/usr/bin/env python3
"""Headless browser checks for Shinogi.

    python3 tools/test/run.py            # sweep, links, behaviour, phone, home, load, rank, print, axe
    python3 tools/test/run.py sweep axe  # just these
    python3 tools/test/run.py offline    # service worker (starts a local server)

Each suite is a JS file in suites/ that runs *inside* the app's main script block (so it can see S, FEAT,
showSmith and the rest), then reports through document.title as `RESULT {json}`. The data files are served
by a fetch shim, so no server is needed except for the offline suite. Needs Chromium or Chrome.
Exit code 1 if any suite fails.
"""
import json, glob, os, re, sys, shutil, subprocess, html, time, threading, urllib.request, http.server, functools, tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT, CACHE = os.path.join(HERE, '.out'), os.path.join(HERE, '.cache')
AXE_URL = 'https://unpkg.com/axe-core@4.10.2/axe.min.js'
BLOCK = '<script>\n{\nconst $=s=>document.querySelector(s);'
JOBS = threading.Semaphore(max(2, min(8, (os.cpu_count() or 4) // 2)))  # browsers open at once
MIN_W = 500  # Chrome will not make a window narrower than this, so phone widths run in a frame
DEFAULT = ['split', 'sweep', 'links', 'behaviour', 'phone', 'home', 'load', 'rank', 'print', 'axe']


def browser():
    for b in ('chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable'):
        if shutil.which(b):
            return b
    sys.exit('No Chromium or Chrome found on PATH.')


def page(suite_js, extra_head=''):
    """index.html with the data shim in <head> and the suite injected at the end of the main block."""
    h = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    data = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(ROOT, 'data', '*.json'))}
    data.update({'st/' + os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(ROOT, 'data', 'st', '*.json'))})
    shim = ('<script>const __D=' + json.dumps(data, ensure_ascii=False) +
            ";const __f=window.fetch,__GOT=[];window.fetch=async u=>{const m=String(u).match(/data\\/([\\w\\/-]+)\\.json/);if(m){__GOT.push(m[1]);if(window.__DOWN&&window.__DOWN.test(m[1]))throw new Error('down')}"
            "if(m&&__D[m[1]])return new Response(JSON.stringify(__D[m[1]]),{status:200});return __f(u)};"
            "sessionStorage.setItem('shinogi.intro','1');localStorage.clear()</script>" + extra_head)
    h = h.replace('<head>', '<head>' + shim, 1)
    i = h.index(BLOCK); j = h.index('</script>', i); k = h.rindex('}', i, j)
    common = open(os.path.join(HERE, 'suites', '_common.js'), encoding='utf-8').read()
    return h[:k] + '\n' + common + '\n' + suite_js + '\n' + h[k:]


def run_page(name, doc, size='1300,900', budget=400000, timeout=240, flags=()):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + '.html')
    open(p, 'w', encoding='utf-8').write(doc)
    w, ht = map(int, size.split(','))
    if w < MIN_W:
        inner, p = os.path.basename(p), os.path.join(OUT, name + '.frame.html')
        open(p, 'w', encoding='utf-8').write(f'<!DOCTYPE html><title>wait</title><style>body{{margin:0}}iframe{{border:0;display:block}}</style><script>addEventListener("message",e=>{{if(String(e.data).startsWith("RESULT "))document.title=e.data}})</script><iframe src="{inner}" width="{w}" height="{ht}"></iframe>')
        size = f'{MIN_W},{ht}'
    with JOBS, tempfile.TemporaryDirectory(prefix='shinogi-test-', ignore_cleanup_errors=True) as prof:
        return _browse(p, size, budget, timeout, [f'--user-data-dir={prof}', *flags])


def _browse(p, size, budget, timeout, flags):
    cmd = [browser(), '--headless=new', '--disable-gpu', f'--window-size={size}', f'--virtual-time-budget={budget}', *flags, '--dump-dom', 'file://' + p]
    for attempt in (1, 2):  # headless Chrome now and then hangs on exit; one retry clears it
        try:
            dom = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout).stdout
            break
        except subprocess.TimeoutExpired:
            if attempt == 2:
                return {'ok': False, 'error': f'timed out twice after {timeout}s'}
            print(f'  (browser hung after {timeout}s, retrying)', flush=True)
    m = re.search(r'<title>RESULT (.*?)</title>', dom, re.S)
    if not m:
        return {'ok': False, 'error': 'the suite did not report (page error or too slow)'}
    return json.loads(html.unescape(m.group(1)))


def suite(name):
    return open(os.path.join(HERE, 'suites', name + '.js'), encoding='utf-8').read()


def axe_js():
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, 'axe.min.js')
    if not os.path.exists(p):
        print('  fetching axe-core 4.10.2 once into tools/test/.cache …')
        req = urllib.request.Request(AXE_URL, headers={'User-Agent': 'shinogi-tests'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=60).read())
    return open(p, encoding='utf-8').read()


def sharded(name, n, make, **kw):
    """Run one suite over n browsers, each checking every nth item, and add up what they report."""
    with ThreadPoolExecutor(n) as ex:
        rs = list(ex.map(lambda i: run_page(f'{name}-{i}', make(f'<script>window.__SHARD=[{i},{n}]</script>'), **kw), range(n)))
    tot = {}
    for r in rs:
        for k, v in r.get('n', {}).items(): tot[k] = tot.get(k, 0) + v
    return rs, tot, sum((r.get('problems') or ([r['error']] if 'error' in r else []) for r in rs), [])


def run_cards(name, good):
    rs, tot, bad = sharded(name, 3, lambda head: page(suite(name), head))
    bad = list(dict.fromkeys(bad))
    return {'ok': all(r['ok'] for r in rs), 'detail': ', '.join(f'{v} {k}' for k, v in tot.items()) + (f' · {len(bad)} bad' if bad else f' · {good}'), 'problems': bad}


def run_axe():
    lib = '<script>' + axe_js().replace('</script>', '<\\/script>') + '</script>'
    def one(size):
        w = int(size.split(',')[0])
        rs, tot, bad = sharded(f'axe-{w}', 4, lambda head: page(suite('axe'), head + lib), size=size, budget=200000)
        bad += [f"asked for {w}px, tested at {r['width']}px" for r in rs if r.get('width', w) != w]
        return {'ok': all(r['ok'] for r in rs) and not bad, 'detail': f"{w}px: {tot.get('scans', 0)} scans, {len(bad) or 'no'} violations", 'problems': [f'{w}px {b}' for b in bad]}
    with ThreadPoolExecutor(2) as ex:
        res = list(ex.map(one, ('1300,900', '390,844')))
    return {'ok': all(r['ok'] for r in res), 'detail': ' | '.join(r['detail'] for r in res), 'problems': sum((r['problems'] for r in res), [])}


def run_offline():
    """Register sw.js on a local server, view two photos, then block outside hosts and load them again."""
    srv_dir = os.path.join(OUT, 'sw'); shutil.rmtree(srv_dir, ignore_errors=True); os.makedirs(srv_dir)
    for f in ('index.html', 'sw.js', 'manifest.webmanifest', 'icons', 'data'):
        os.symlink(os.path.join(ROOT, f), os.path.join(srv_dir, f))
    W = json.load(open(os.path.join(ROOT, 'data', 'images.json'), encoding='utf-8'))
    us = [p['u'] for v in W.values() for p in v]
    pick = [next(u for u in us if 'wikimedia' in u), next(u for u in us if 'wikimedia' not in u)]
    load = "const load=u=>new Promise(r=>{const i=new Image();i.onload=()=>r('ok');i.onerror=()=>r('err');i.src=u});"
    one = ("<!DOCTYPE html><title>wait</title><script>" + load + "navigator.serviceWorker.register('sw.js');"
           "navigator.serviceWorker.addEventListener('controllerchange',()=>Promise.all(" + json.dumps(pick) + ".map(load)).then(async rs=>{"
           "navigator.serviceWorker.controller.postMessage('stories');await new Promise(r=>setTimeout(r,2500));const st=await caches.match('data/stories.json'),ix=await caches.match('data/st/index.json');const n=(await (await caches.open('shinogi-img')).keys()).length;"
           "document.title='RESULT '+JSON.stringify({ok:rs.every(x=>x==='ok')&&n>=2&&!!st&&!!ix,detail:'online: '+rs+', cached '+n+', stories '+(st&&ix?'saved':'MISSING')})}))</script><script src='/slow'></script>")
    two = ("<!DOCTYPE html><title>wait</title><script>" + load + "navigator.serviceWorker.ready.then(()=>{const go=()=>Promise.all(" + json.dumps(pick + ['https://upload.wikimedia.org/never-cached.jpg']) +
           ".map(load)).then(rs=>document.title='RESULT '+JSON.stringify({ok:rs[0]==='ok'&&rs[1]==='ok'&&rs[2]==='err',detail:'hosts blocked: '+rs}));"
           "navigator.serviceWorker.controller?go():navigator.serviceWorker.addEventListener('controllerchange',go)})</script><script src='/slow'></script>")
    open(os.path.join(srv_dir, 't1.html'), 'w').write(one); open(os.path.join(srv_dir, 't2.html'), 'w').write(two)

    class H(http.server.SimpleHTTPRequestHandler):
        def do_GET(self):
            if self.path.startswith('/slow'):  # holds the load event open so --dump-dom waits for the worker
                time.sleep(20); self.send_response(200); self.send_header('Content-Type', 'text/javascript'); self.end_headers(); self.wfile.write(b'//'); return
            return super().do_GET()
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=srv_dir))
    port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
    prof = os.path.join(OUT, 'swprofile'); shutil.rmtree(prof, ignore_errors=True)
    out = []
    try:
        for page_name, extra in (('t1.html', []), ('t2.html', ['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])):
            dom = subprocess.run([browser(), '--headless=new', '--disable-gpu', f'--user-data-dir={prof}', *extra, '--dump-dom', f'http://127.0.0.1:{port}/{page_name}'],
                                 capture_output=True, text=True, timeout=120).stdout
            m = re.search(r'<title>RESULT (.*?)</title>', dom, re.S)
            out.append(json.loads(html.unescape(m.group(1))) if m else {'ok': False, 'detail': page_name + ' did not report'})
    finally:
        srv.shutdown()
    return {'ok': all(r['ok'] for r in out), 'detail': ' · '.join(r['detail'] for r in out)}


def run_print():
    """Print real PDFs and check that every story note can be read on them. Text that is laid out but
    invisible (an animation caught at its first frame, say) is missing from the PDF's text, so this sees it."""
    if not shutil.which('pdftotext'):
        return {'ok': True, 'detail': 'skipped: pdftotext (poppler) is not installed'}
    class H(http.server.SimpleHTTPRequestHandler):
        def do_GET(self):
            if self.path != '/worksheet.html': return super().do_GET()
            h = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read().replace('<head>', "<head><script>window.print=()=>{};setTimeout(()=>document.querySelector('#kblank').click(),5000)</script>", 1).encode()
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers(); self.wfile.write(h)
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    os.makedirs(OUT, exist_ok=True); prof = os.path.join(OUT, 'printprofile'); shutil.rmtree(prof, ignore_errors=True)
    D = json.load(open(os.path.join(ROOT, 'data', 'stories.json'), encoding='utf-8')); flat = lambda x: re.sub(r'\W+', '', x)
    problems, n = [], 0
    try:
        # every section prints as it stands (all but Kantei once came out blank), in the light theme's ink, and the worksheet keeps to one page
        base = f'http://127.0.0.1:{srv.server_address[1]}'
        sections = {'home': 'Who made', 'kantei': 'Kantei study sheet', 'kata': 'Its features', 'smiths': 'Awataguchi', 'lineage': 'Masamune', 'lineage/timeline': 'Munechika',
                    'market': 'Market ledger', 'library': 'The Japanese Sword', 'fittings': 'Parts of a mounting', 'reference': 'Blade anatomy', 'worksheet': 'Kantei worksheet'}
        def section(name):
            pdf = os.path.join(OUT, 'print-view-' + name.replace('/', '-') + '.pdf')
            if os.path.exists(pdf): os.remove(pdf)
            url = base + ('/worksheet.html#kantei' if name == 'worksheet' else '/index.html#' + name)
            with JOBS, tempfile.TemporaryDirectory(prefix='shinogi-test-', ignore_cleanup_errors=True) as p:
                subprocess.run([browser(), '--headless=new', '--disable-gpu', f'--user-data-dir={p}', '--virtual-time-budget=15000', '--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1',
                                '--no-pdf-header-footer', f'--print-to-pdf={pdf}', url], capture_output=True, timeout=60)
            if not os.path.exists(pdf): return f'{name}: no PDF was made'
            text = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
            if flat(sections[name]) not in flat(text): return f'{name}: prints without "{sections[name]}" ({len(flat(text))} letters in all)'
            if name == 'worksheet' and text.count('\f') != 1: return f'worksheet: should be one page, is {text.count(chr(12))}'
        with ThreadPoolExecutor(len(sections)) as ex:
            problems += [x for x in ex.map(section, sections) if x]
        for kind, i in (('smith', 'yoshimitsu'), ('smith', 'masamune'), ('smith', 'masahide'), ('school', 'awataguchi')):
            pdf = os.path.join(OUT, f'print-{i}.pdf')
            if os.path.exists(pdf): os.remove(pdf)
            subprocess.run([browser(), '--headless=new', '--disable-gpu', f'--user-data-dir={prof}', '--virtual-time-budget=20000', '--no-pdf-header-footer', f'--print-to-pdf={pdf}',
                            f'http://127.0.0.1:{srv.server_address[1]}/index.html#{kind}/{i}'], capture_output=True, timeout=120)
            if not os.path.exists(pdf): problems.append(f'{i}: no PDF was made'); continue
            text = flat(subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout)
            notes = [re.sub(r'\s*\[\[[^\]]+\]\]', '', x)[:45] for k in 'pk' for x in D[kind][i].get(k, [])]
            # an essay has citation numbers inside its paragraphs, so each stretch between them is looked for
            notes += [s.strip()[:45] for x in D[kind][i].get('e', []) for s in re.split(r'\[\[[^\]]+\]\]', x) if s.strip()]
            lost = [x for x in notes if flat(x) not in text]; n += len(notes)
            if lost: problems.append(f'{i}: {len(lost)} of {len(notes)} notes are invisible on paper, first: {lost[0]}')
    finally:
        srv.shutdown()
    return {'ok': not problems, 'detail': f'{n} story notes readable on paper, {len(sections)} sections print' if not problems else 'print lost story text', 'problems': problems}


RUNNERS = {
    'split': lambda: run_page('split', page(suite('split'))),
    'sweep': lambda: run_cards('sweep', 'all clean'),
    'links': lambda: run_cards('links', 'none broken'),
    'behaviour': lambda: run_page('behaviour', page(suite('behaviour')), budget=120000, timeout=300),
    'phone': lambda: run_page('phone', page(suite('behaviour'), '<script>window.__WANT=390</script>'), size='390,844', budget=120000, timeout=300),
    'home': lambda: run_page('home', page(suite('home'))),
    'load': lambda: run_page('load', page(suite('load'))),
    'rank': lambda: run_page('rank', page(suite('rank'))),
    'print': run_print,
    'axe': run_axe,
    'offline': run_offline,
}

if __name__ == '__main__':
    names = sys.argv[1:] or DEFAULT
    bad = [n for n in names if n not in RUNNERS]
    if bad:
        sys.exit(f"Unknown suite: {', '.join(bad)}. Choose from: {', '.join(RUNNERS)}")
    failed = 0
    def timed(n):
        t = time.time(); r = RUNNERS[n](); return n, r, time.time() - t
    with ThreadPoolExecutor(len(names)) as ex:  # suites run side by side; JOBS caps the browsers
        for n, r, s in ex.map(timed, names):
            print(f"{n}\n  {'ok  ' if r['ok'] else 'FAIL'} {r.get('detail') or r.get('error', '')}  ({s:.0f}s)", flush=True)
            for p in r.get('problems', [])[:40]:
                print('     -', p)
            failed += not r['ok']
    sys.exit(1 if failed else 0)
