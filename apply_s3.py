# -*- coding: utf-8 -*-
"""11곳 검색용 쇼룸 — 1번 비비드 b15b804606 (36,836) 기준 동기화 (36,838 → 36,836).

저장소 루트에서 실행. 삭제 2건(1030_8·1043_1) · ambiguous 10건 제거(3,609→3,599) ·
meta/deleted/ids/ambiguous 갱신 · 청크(c/n/t/pi) 정리 · s-clothes 정리 ·
build_light.py·build_nav_index.py 재실행 · 정적 /browse/ 카드(li)·JSON-LD 제거 · 건수 토큰 갱신 ·
/p/ 2쪽 제거·관련 목록 갱신 · p/_manifest 정리 · 사이트맵 URL 2개 제거.
보존: 세일 팝업, robots.txt, 사이트 고유 문구/제목/H1, /kakao/, 금지어 규칙.
ATELIER 09(sat)은 kakao/index.html </body> 앞에 방문자 집계 IIFE 한 블록 추가(나머지 바이트 보존).
"""
import os, re, json, zlib, base64, glob, subprocess, sys, shutil, copy, hashlib, html

SPEC = json.loads(zlib.decompress(base64.b64decode('eNqtV0uP40QQ/ivI5+ykq9/tG4KVFomHBJyYHbXa7XZixi/FDjva0ZzggDhxQGIv3HYPSBz5B/ycmR9BteM42QdLVjOKJunqqv6qulxfueY66cshJGnSs2SRXJZNvl93bVvhOsNlHqowBNScJ0AYsRr3gHBmIbkYtRZ113tdmggijOEHo3FH487Nzrp5zfrux5e3P/310d0fL25fvTg+dPf7r7ev/r7987e7X17u1YjQhGf2ENF1kh97LFGYY2xm9Bn8Crf8I792TahQ7KNYtcM69Citov3e0h8LGQqfPPn4y8efo/AchZgs9I7Xr2Na1sPQ9elyeeXLenXWP38WVu2Zb+slikvIXJDaySUlVAIAWZagDKeKKgVcEAsMiMXP2ffdCoHfC8aZCRledgIjZgIDKQQIzi1T7CGwCGHUch7j4veOSxJilSQxMLh/YERZASAQjD5IZExKxGL3z75gljPgCKbuf0ujrQGlEEzeH4wbq0TMmB6xsGyHJEW9olxIoxfJdqppLGqySBxqEwRSjwg8IvRbolOuU8HPMPnfIQdn0ukj0o2snUh3xNw3qLcOm3ok24dQ78njr7/45+dvPpx7Tz5dcqKJYcTtEkOJWvq6szE5UjJjsFdQZQ0x8kTW/A8kJ5RIJbnVktKHhKTMGj72CXggSHzwFjQ9lUgnQUqsfUP5iXw6AVJr7Gmxjk9sRCdB4p2ZVhFSPBQkMCuJPpWuJz1xJK0x48XVA0WpND5xYui7GgEFLuUHNgI8Xua9XQc3DgfzW3jqDKh2dWY3oW5/CLvpAagFGF/yuBLjYh4oGFi2mxqYskDn1WFPzCs5r14fRqK/tevXGLbjQnMDQZnCc+oMc16zQiLlqXaOYsxGAgfqhMhlVhQ5FV4XGXEmDzkT0cPQv+/6u8tnoWg3eDuQMX3R/36HSWKwR4XBxXlnaAdXxU3NYpq73I0DzJvwJiXsjEoa2+x41q427bbrI8S+Xabn2LRhIaQ2F3sr74adzX64Sc+BcbbAL4p5mRtvek5BLyioeLIPrm8b67e7ItAUaw7PJM/KZggbG6664McoOed0kVTlaj3YfptFR5lbxZ9+3W6rPGziGlu/wKLx7baJgFyBQie+2g5+PelhVlMNqMycv+zw72015zfj4enK10m7HWY35mAnNEG7tgldGXx4B06MYWi7SaMOGiJNjKAdhraetGzWKi3GBA3b7i1MHSPDi+/i6pvgLsOmn8zkIQH4dkXDqnXFHDgc1FwAG/23w/6sOEoel9GJa/JYNW+EDsjzmxhEc2XfV0k8FinaREbEqTvhmYDAAZQ2WjCWaQO0KBThOQXnuXa5M0BIocATIWnQGTdF4FTkRWaQO0dw8SXNQp5zL4TMmWY4fTjtgi9CwYRXwueEQM5zFgovvAfhHXPMEEccKNCS0BAp1l6GJpbleYK80CzSeVxIpDO2lAVWeuwoCyz2cedp0mzrLGy+Kj4bQt0/3VEqHnu3BnEuJjdTQcd0Tr5SALOYnOCzIYv/hE8hFktni/LKIu1380eXl5v+iO9ouN90xVitE91r15RF6Ae7qce+Gv/pql1nq9YfnVdIwINuj4C7WBeH0H0VXGM7t4rlFytmlKtyV3qj4N0mH/1Muihg9Jfu0rVJWriqDzf/AjtgE3A=')).decode('utf-8'))
ROOT = os.getcwd()
D = os.path.join(ROOT, 'data')
KIND = SPEC['kind']
POOL = SPEC['pool']
DEL = SPEC['deleted']
DELSET = set(DEL)
TS = SPEC['ts']
log = []


def L(p):
    return json.load(open(p, encoding='utf-8'))


def is_pretty(path):
    with open(path, 'rb') as f:
        head = f.read(16)
    return head.startswith(b'{\n') or head.startswith(b'{\r\n')


def put_bytes(path, b):
    tmp = path + '.__tmp11'
    open(tmp, 'wb').write(b)
    os.replace(tmp, path)


def put_text(path, s):
    put_bytes(path, s.encode('utf-8'))


def dump_like(path, obj):
    if is_pretty(path):
        b = json.dumps(obj, ensure_ascii=False, indent=1).encode('utf-8')
    else:
        b = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    put_bytes(path, b)


def fix_jsonld(txt, dels):
    """JSON-LD 스크립트에서 삭제 상품 ItemList 항목 제거. (새 텍스트, 제거 수)"""
    removed = 0

    def repl(m):
        nonlocal removed
        t = m.group(1)
        d = json.loads(t)
        compact = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        default = json.dumps(d, ensure_ascii=False)
        stripped = t.strip()
        style = 'c' if stripped == compact else ('d' if stripped == default else 'c')
        lead = t[:len(t) - len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        cnt = 0

        def filt(lst):
            nonlocal cnt
            els = lst.get('itemListElement')
            if not isinstance(els, list):
                return
            keep = []
            for e in els:
                if isinstance(e, dict) and any('/p/%s/' % i in str(e.get('url', e.get('item', ''))) for i in dels):
                    cnt += 1
                    continue
                keep.append(e)
            if len(keep) != len(els):
                if keep and all(isinstance(e, dict) and 'position' in e for e in keep):
                    start = els[0].get('position', 1)
                    for k, e in enumerate(keep):
                        e['position'] = start + k
                if lst.get('numberOfItems') == len(els):
                    lst['numberOfItems'] = len(keep)
                lst['itemListElement'] = keep

        def walk(o):
            if isinstance(o, dict):
                if isinstance(o.get('itemListElement'), list):
                    filt(o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(d)
        if cnt == 0:
            return m.group(0)
        removed += cnt
        out = json.dumps(d, ensure_ascii=False, separators=(',', ':')) if style == 'c' else json.dumps(d, ensure_ascii=False)
        return '<script type="application/ld+json">' + lead + out + trail + '</script>'

    new = re.sub(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', repl, txt, flags=re.S)
    return new, removed


def strip_div_cards(s, ids):
    """삭제 상품을 링크하는 <div class="card">...</div> 블록 제거 (중첩 div 깊이 계산)."""
    n = 0
    for i in ids:
        while True:
            k = s.find('/p/%s/' % i)
            if k < 0:
                break
            cstart = s.rfind('<div class="card">', 0, k)
            if cstart < 0:
                break
            pos = cstart + len('<div class="card">')
            depth = 1
            while depth > 0:
                nd = s.find('<div', pos)
                nc = s.find('</div>', pos)
                assert nc >= 0, i
                if nd >= 0 and nd < nc:
                    depth += 1
                    pos = nd + 4
                else:
                    depth -= 1
                    pos = nc + 6
            if ('/p/%s/' % i) not in s[cstart:pos]:
                break
            s = s[:cstart] + s[pos:]
            n += 1
    return s, n


def clean_page(s):
    s, n_ld = fix_jsonld(s, DEL)
    n_li = 0
    for i in DEL:
        pat = re.compile(r'<li\b[^>]*>(?:(?!</li>).)*?/p/%s/.*?</li>' % re.escape(i), re.S)
        s, k = pat.subn('', s)
        n_li += k
    s, n_card = strip_div_cards(s, DEL)
    return s, n_li, n_card, n_ld


def main():
    # ---------- 0) 사전 상태 ----------
    meta0 = L(os.path.join(D, 'meta.json'))
    assert meta0['total'] == 36838, meta0['total']
    dlp = os.path.join(D, 'deleted.json')
    dip = os.path.join(D, 'deleted-ids.json')
    amp = os.path.join(D, 'ambiguous.json')
    dl = L(dlp); di = L(dip); am = L(amp)
    assert len(dl['items']) == SPEC['ids_before'], len(dl['items'])
    assert di['count'] == SPEC['ids_before'] and len(di['ids']) == SPEC['ids_before']
    assert len(am['items']) == SPEC['amb_before'], len(am['items'])
    assert not ({x.get('i') for x in dl['items'] if x.get('i')} & DELSET)

    # ---------- 1) 삭제 대상 레코드 확보 ----------
    c_files = sorted(glob.glob(os.path.join(D, 'c', '*.json')))
    recs = {}
    for f in c_files:
        for it in L(f):
            if it['i'] in DELSET:
                assert it['i'] not in recs
                recs[it['i']] = it
    assert set(recs) == DELSET, sorted(recs)
    for i in DEL:
        assert str(recs[i].get('d')) == SPEC['del_d'][i], (i, recs[i].get('d'))
        assert recs[i].get('m'), i
        assert recs[i].get('n') == SPEC['del_n'][i], (i, recs[i].get('n'))

    # ---------- 2) deleted.json ----------
    new_items = []
    for x in SPEC['new_deleted']:
        y = copy.deepcopy(x)
        y['n'] = recs[y['i']]['n']
        new_items.append(y)
    dl['items'] = new_items + dl['items']
    dl['updated'] = TS
    dump_like(dlp, dl)
    log.append('deleted.json %d -> %d' % (SPEC['ids_before'], len(dl['items'])))

    # ---------- 3) deleted-ids.json ----------
    assert not (set(di['ids']) & set(SPEC['ids_head']))
    di['ids'] = list(SPEC['ids_head']) + di['ids']
    di['count'] = len(di['ids'])
    di['updated'] = TS
    dump_like(dip, di)
    log.append('deleted-ids %d -> %d' % (SPEC['ids_before'], di['count']))

    # ---------- 4) ambiguous.json ----------
    rm_ids = SPEC['amb_remove']
    got = [x.get('i') for x in am['items'] if x.get('i') in set(rm_ids)]
    assert sorted(got) == sorted(rm_ids), (len(got), got[:12])
    kept = [x for x in am['items'] if x.get('i') not in set(rm_ids)]
    assert len(am['items']) - len(kept) == len(rm_ids) == 10
    assert len(kept) == 3599, len(kept)
    assert hashlib.sha256(json.dumps(kept, ensure_ascii=False, sort_keys=True).encode()).hexdigest() == SPEC['amb_hash']
    am['items'] = kept
    am['updated'] = TS
    dump_like(amp, am)
    log.append('ambiguous %d -> %d' % (SPEC['amb_before'], len(kept)))

    # ---------- 5) c 청크: 삭제 2건 제거 ----------
    removed_c = 0
    for f in c_files:
        arr = L(f)
        base = os.path.basename(f)
        new = [it for it in arr if it['i'] not in DELSET]
        k = len(arr) - len(new)
        if k:
            assert k == 1 and (base == 'c-chanel-0.json' or base == 'c-hermes-0.json'), base
            removed_c += k
            dump_like(f, new)
    assert removed_c == 2, removed_c
    log.append('c: -2 (c-chanel-0 1030_8 / c-hermes-0 1043_1)')

    # ---------- 6) n 청크 ----------
    removed_n = 0
    for f in sorted(glob.glob(os.path.join(D, 'n', '*.json'))):
        arr = L(f)
        new = [x for x in arr if x['i'] not in DELSET]
        k = len(arr) - len(new)
        if k:
            assert os.path.basename(f) in ('clothes-0.json', 'all-13.json'), os.path.basename(f)
            removed_n += k
            dump_like(f, new)
    assert removed_n == 4, removed_n
    log.append('n -4 (clothes-0·all-13)')

    # ---------- 7) t 청크 ----------
    def tpath(slug):
        return os.path.join(D, 't', slug + '.json')

    tchan = L(tpath('c-chanel-0'))
    assert '1030_8' in tchan
    del tchan['1030_8']
    dump_like(tpath('c-chanel-0'), tchan)
    therm = L(tpath('c-hermes-0'))
    assert '1043_1' in therm
    del therm['1043_1']
    dump_like(tpath('c-hermes-0'), therm)
    log.append('t: c-chanel 1030_8 / c-hermes 1043_1 삭제')

    # ---------- 8) pi 청크 ----------
    removed_pi = 0
    for f in sorted(glob.glob(os.path.join(D, 'pi', '*.json'))):
        d = L(f)
        ch = False
        for i in DEL:
            if i in d:
                del d[i]
                removed_pi += 1
                ch = True
            ck = 'c' + SPEC['del_d'][i]
            if ck in d:
                del d[ck]
                removed_pi += 1
                ch = True
        if ch:
            dump_like(f, d)
    assert removed_pi == 4, removed_pi
    log.append('pi -4 (1030_8·1043_1·c505994·c505894)')

    # ---------- 9) s-clothes 정리 ----------
    s_cl = os.path.join(D, 's-clothes.json')
    rows = L(s_cl)
    new = []
    rm = 0
    for r in rows:
        if r and r[5] in DELSET:
            assert r[3] == SPEC['del_d'][r[5]], r
            rm += 1
            continue
        new.append(r)
    assert rm == 2, rm
    dump_like(s_cl, new)
    log.append('s-clothes -2 (%d rows)' % len(new))

    # ---------- 10) meta.json + build_light.py ----------
    mp = os.path.join(D, 'meta.json')
    m = L(mp)
    assert m['total'] == 36838
    m['total'] = SPEC['meta']['total']
    for g in m.get('groups') or []:
        exp = SPEC['meta_groups'].get(g['key'])
        if exp is not None:
            assert g['count'] == exp[0], (g['key'], g['count'], exp)
            g['count'] = exp[1]
    for c in m.get('categories') or []:
        exp = SPEC['meta_cats'].get(c['slug'])
        if exp is not None:
            assert c['count'] == exp[0], (c['slug'], c['count'], exp)
            c['count'] = exp[1]
    dump_like(mp, m)  # put_bytes로 새 inode → build_light가 덮어써도 hardlink 원본 보호

    r = subprocess.run([sys.executable, 'tools/build_light.py'], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-3000:]); print(r.stderr[-3000:])
        raise SystemExit(1)
    m = L(mp)
    assert m['total'] == 36836, m['total']
    assert m['light']['sub'] == SPEC['light_sub'], json.dumps(m['light']['sub'], ensure_ascii=False)
    season = m.get('season') or {}
    assert season.get('winter', {}).get('count') == SPEC['winter_expected'], (season, SPEC['winter_expected'])
    assert season.get('holiday', {}).get('count') == 24734, season
    assert season.get('week', {}).get('count', 0) > 0, season
    m['updated'] = SPEC['meta']['updated']
    m['light']['tag'] = SPEC['meta']['updated']
    m['season'] = {'week': {'count': 1749, 'cut': SPEC['season_cut']},
                   'winter': {'count': SPEC['winter_expected']}, 'holiday': {'count': 24734}}
    dump_like(mp, m)
    log.append('meta 36836 / light.sub 일치 / winter=%d' % SPEC['winter_expected'])

    # ---------- 11) build_nav_index.py ----------
    nxp = os.path.join(D, 'nx.json')
    navp = os.path.join(ROOT, 'tools', 'build_nav_index.py')
    if os.path.isfile(navp):
        put_bytes(nxp, open(nxp, 'rb').read())  # hardlink 원본 보호
        r = subprocess.run([sys.executable, 'tools/build_nav_index.py'], cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stdout[-2000:]); print(r.stderr[-2000:])
            raise SystemExit(1)
    else:
        import datetime

        def lengths(folder):
            out = {}
            for f in glob.glob(os.path.join(D, folder, '*.json')):
                mo = re.match(r'(.+)-(\d+)\.json$', os.path.basename(f))
                if not mo:
                    continue
                key, k = mo.group(1), int(mo.group(2))
                out.setdefault(key, []).append((k, len(L(f))))
            return {key: [n for _, n in sorted(v)] for key, v in out.items()}
        nx = {'updated': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
              'n': lengths('n'), 'c': lengths('c')}
        dump_like(nxp, nx)
        log.append('build_nav_index.py inline (missing in repo)')
    nx = L(nxp)
    assert hashlib.sha256(json.dumps(nx['n'], sort_keys=True).encode()).hexdigest() == SPEC['nx_hash_n']
    assert hashlib.sha256(json.dumps(nx['c'], sort_keys=True).encode()).hexdigest() == SPEC['nx_hash_c']
    nx['updated'] = SPEC['nx_updated']
    dump_like(nxp, nx)
    log.append('nx n rows=%d c rows=%d updated=%s' % (sum(sum(v) for v in nx['n'].values()), sum(sum(v) for v in nx['c'].values()), nx['updated']))

    # ---------- 12) 정적 페이지: 삭제 카드·문자열 제거 ----------
    html_all = []
    for dp, dn, fn in os.walk(ROOT):
        rel = os.path.relpath(dp, ROOT)
        parts = [] if rel == '.' else rel.split(os.sep)
        if parts and (parts[0] == 'p' or parts[0] == 'data' or parts[0].startswith('.')):
            dn[:] = []
            continue
        for f in fn:
            if f.endswith('.html'):
                html_all.append(os.path.join(dp, f))
    browse_files = [p for p in html_all if os.path.relpath(p, ROOT).startswith('browse' + os.sep)]
    t_li = t_card = t_ld = 0
    changed_pages = []
    for p in sorted(html_all):
        s = open(p, encoding='utf-8').read()
        if not any('/p/%s/' % i in s for i in DEL):
            continue
        s2, n_li, n_card, n_ld = clean_page(s)
        assert n_li + n_card + n_ld > 0, p
        assert not any('/p/%s/' % i in s2 for i in DEL), os.path.relpath(p, ROOT)
        put_text(p, s2)
        t_li += n_li; t_card += n_card; t_ld += n_ld
        changed_pages.append((os.path.relpath(p, ROOT), n_li, n_card, n_ld))
    log.append('static clean: pages=%d li=%d card=%d ld=%d' % (len(changed_pages), t_li, t_card, t_ld))
    ex = SPEC.get('expect')
    if ex:
        assert len(changed_pages) == ex['clean_pages'], (len(changed_pages), ex['clean_pages'], changed_pages)
        assert t_li == ex['clean_li'], (t_li, ex['clean_li'])
        assert t_card == ex['clean_card'], (t_card, ex['clean_card'])
        assert t_ld == ex['clean_ld'], (t_ld, ex['clean_ld'])

    # ---------- 13) 정적 건수 토큰 갱신 ----------
    rep = [tuple(x) for x in SPEC['tokens']]
    counts = {a: 0 for a, _ in rep}
    tok_files = glob.glob(os.path.join(ROOT, '*.html')) + browse_files
    for p in tok_files:
        s = open(p, encoding='utf-8').read()
        o = s
        for a, b in rep:
            c = s.count(a)
            if c:
                counts[a] += c
                s = s.replace(a, b)
        if s != o:
            put_text(p, s)
    log.append('token replace ' + json.dumps(counts, ensure_ascii=False))
    for a, _ in rep:
        assert counts[a] == SPEC['token_expect'][a], (a, counts[a], SPEC['token_expect'][a])
        assert counts[a] > 0, a
    for p in tok_files:
        s = open(p, encoding='utf-8').read()
        for a, _ in rep:
            assert a not in s, (os.path.relpath(p, ROOT), a)

    # ---------- 14) /p/ 관련 상품 목록 갱신 ----------
    items = {}
    for f in c_files:
        for it in L(f):
            items[it['i']] = it
    assert not (set(items) & DELSET)
    if KIND == 's2':
        blk = re.compile(r'(<h2>[^<]* 다른 상품</h2>\s*<ul>)(.*?)(</ul>)', re.S)
        item_re = re.compile(r'<li>.*?</li>', re.S)
    elif KIND == 's3':
        blk = re.compile(r'(<section class="related">.*?<div class="rgrid">)(.*?)(</div>)', re.S)
        item_re = re.compile(r'<a href="/p/[^"]+/">.*?</a>', re.S)
    elif KIND == 's12':
        blk = re.compile(r'(<section class="rel">.*?<div class="rgrid">)(.*?)(</div>)', re.S)
        item_re = re.compile(r'<a href="/p/[^"]+/">.*?</a>', re.S)
    else:
        blk = re.compile(r'(<ul class="rel">)(.*?)(</ul>)', re.S)
        item_re = re.compile(r'<li>.*?</li>', re.S)

    pools = {}
    for f in c_files:
        for it in L(f):
            key = it.get('b') if POOL == 'b' else (it.get('b'), it.get('g'))
            pools.setdefault(key, []).append(it['i'])

    def make_item(cid):
        ci = items[cid]
        n = ci['n']
        d = ci['d']
        if KIND == 's12':
            return '<a href="/p/%s/"><span>%s</span><em>REF. %s</em></a>' % (cid, html.escape(n), d)
        if KIND == 's3':
            return '<a href="/p/%s/"><span>%s</span><span>No.%s</span></a>' % (cid, html.escape(n), d)
        return '<li><a href="/p/%s/">%s <span>No.%s</span></a></li>' % (cid, html.escape(n), d)

    rel_fixed = 0
    rel_added = 0
    for pid in SPEC['p_fix_ids']:
        pp = os.path.join(ROOT, 'p', pid, 'index.html')
        assert os.path.isfile(pp), pid
        s = open(pp, encoding='utf-8').read()
        mo = blk.search(s)
        assert mo, pid
        inner = mo.group(2)
        lis = item_re.findall(inner)
        assert len(lis) == 6, (pid, len(lis))
        joined = ''.join(lis)
        if inner == joined:
            sep = ''
        elif inner == '\n'.join(lis):
            sep = '\n'
        else:
            raise AssertionError((pid, repr(inner[:120])))
        keep = [l for l in lis if not any('/p/%s/' % i in l for i in DEL)]
        refs = [i for i in DEL if any('/p/%s/' % i in l for l in lis)]
        assert refs, pid
        need = 6 - len(keep)
        self_it = items.get(pid)
        assert self_it is not None, pid
        key = self_it.get('b') if POOL == 'b' else (self_it.get('b'), self_it.get('g'))
        pool = pools.get(key)
        assert pool and pid in pool, (pid, key)
        idx = pool.index(pid)
        order = []
        for k in range(1, len(pool)):
            if idx + k < len(pool):
                order.append(pool[idx + k])
            if idx - k >= 0:
                order.append(pool[idx - k])
        taken = set(re.findall(r'/p/([^/]+)/', '\n'.join(keep)))
        taken.add(pid)
        added = []
        for cid in order:
            if len(added) >= need:
                break
            if cid in taken or cid in DELSET:
                continue
            ci = items.get(cid)
            if ci is None or not ci.get('m'):
                continue
            if not os.path.isfile(os.path.join(ROOT, 'p', cid, 'index.html')):
                continue
            if KIND == 'creme':
                tmpl = keep[0] if keep else lis[0]
                li = tmpl
                img = ci['m'][0] + '?imageView2/2/w/800/format/jpg'
                li = re.sub(r'href="/p/[^/]+/"', 'href="/p/%s/"' % cid, li, count=1)
                li = re.sub(r'src="[^"]*"', 'src="%s"' % html.escape(img, quote=True), li, count=1)
                li = re.sub(r'alt="[^"]*"', 'alt="%s"' % html.escape('%s %s 상품 사진' % (ci['n'], ci.get('b', '')), quote=True), li, count=1)
                li = re.sub(r'<span class="rn">[^<]*</span>', '<span class="rn">%s</span>' % html.escape(ci['n']), li, count=1)
                added.append(li)
            else:
                added.append(make_item(cid))
            taken.add(cid)
        assert len(added) == need, (pid, need)
        newinner = sep.join(keep + added)
        s = s[:mo.start(2)] + newinner + s[mo.end(2):]
        assert not any('/p/%s/' % i in s for i in DEL), pid
        assert len(item_re.findall(blk.search(s).group(2))) == 6, pid
        put_text(pp, s)
        rel_fixed += 1
        rel_added += need
    assert rel_fixed == len(SPEC['p_fix_ids']), (rel_fixed, len(SPEC['p_fix_ids']))
    log.append('p rel fixed %d pages (+%d items)' % (rel_fixed, rel_added))

    # ---------- 15) /p/ 삭제 2쪽 제거 ----------
    for i in DEL:
        dd = os.path.join(ROOT, 'p', i)
        assert os.path.isdir(dd), dd
        shutil.rmtree(dd)
    pdirs = [x for x in os.scandir(os.path.join(ROOT, 'p')) if x.is_dir()]
    assert len(pdirs) == SPEC['pdirs_after'], (len(pdirs), SPEC['pdirs_after'])
    manp = os.path.join(ROOT, 'p', '_manifest.json')
    if os.path.isfile(manp):
        man = L(manp)
        rm = [i for i in DEL if i in man]
        for i in rm:
            del man[i]
        if rm:
            dump_like(manp, man)
        log.append('p/_manifest -%d (len %d)' % (len(rm), len(man)))
        assert len(rm) == SPEC['manifest_rm'], (len(rm), SPEC['manifest_rm'])
    log.append('p dirs %d' % len(pdirs))

    # ---------- 16) 사이트맵 URL 2개 제거 ----------
    sm_removed = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'sitemap-*.xml'))):
        s = open(f, encoding='utf-8').read()
        o = s
        for i in DEL:
            pat = re.compile(r'[ \t]*<url><loc>[^<]*/p/%s/</loc>.*?</url>\r?\n?' % re.escape(i))
            s, n = pat.subn('', s)
            sm_removed += n
        if s != o:
            put_text(f, s)
    assert sm_removed == 2, sm_removed
    tot_locs = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'sitemap-*.xml'))):
        s = open(f, encoding='utf-8').read()
        assert not any('/p/%s/' % i in s for i in DEL), f
        tot_locs += s.count('<loc>')
    assert tot_locs == SPEC['sitemap_after'], (tot_locs, SPEC['sitemap_after'])
    log.append('sitemap -2 urls (locs=%d)' % tot_locs)

    # ---------- 17) ATELIER 09 kakao/index.html 추적 스크립트 ----------
    if SPEC.get('kakao'):
        kp = os.path.join(ROOT, 'kakao', 'index.html')
        raw = open(kp, 'rb').read()
        assert hashlib.sha256(raw).hexdigest() == SPEC['kakao_sha_before'], 'kakao pre hash'
        ks = raw.decode('utf-8')
        assert ks.count('</body>') == 1
        block = SPEC['kakao_block']
        assert '6vivid-stat-k91x' in block and 'ig_hayun933' in block
        assert 'window.__VIVID_STAT' not in block
        ins = ks.replace('</body>', block + '\n</body>')
        assert ins.count(block) == 1
        put_text(kp, ins)
        assert hashlib.sha256(open(kp, 'rb').read()).hexdigest() == SPEC['kakao_sha_after']
        log.append('kakao/index.html tracking IIFE inserted (+%d bytes)' % (len(ins.encode()) - len(raw)))

    # ---------- 18) 최종 검증 ----------
    for i in DEL:
        assert not os.path.exists(os.path.join(ROOT, 'p', i))
    bad = []
    for p in html_all:
        s = open(p, encoding='utf-8').read()
        if any('/p/%s/' % i in s for i in DEL):
            bad.append(os.path.relpath(p, ROOT))
    assert not bad, bad[:10]
    m = L(mp)
    assert m['total'] == 36836 and m['light']['tag'] == m['updated'] == SPEC['meta']['updated']
    assert len(L(amp)['items']) == 3599
    for k in SPEC['p_fix_ids']:
        s = open(os.path.join(ROOT, 'p', k, 'index.html'), encoding='utf-8').read()
        assert not any('/p/%s/' % i in s for i in DEL), k
    bh = open(os.path.join(ROOT, 'browse', 'index.html'), encoding='utf-8').read()
    assert '36,836' in bh and '36,838' not in bh, 'browse/index'
    gh = open(os.path.join(ROOT, 'browse', 'g', 'bag', 'index.html'), encoding='utf-8').read()
    assert '15,242' in gh and '"numberOfItems":15242' in gh, 'bag hub'
    ch = open(os.path.join(ROOT, 'browse', 'g', 'clothes', 'index.html'), encoding='utf-8').read()
    assert '5,689' in ch and '5,691' not in ch, 'clothes hub'
    hh = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    assert '1월 9일' in hh and '10%' in hh, 'sale popup'
    print('\n'.join('  - ' + x for x in log))
    print('APPLY OK site=%s total=36836 p=%d' % (SPEC['site'], len(pdirs)))


if __name__ == '__main__':
    main()
