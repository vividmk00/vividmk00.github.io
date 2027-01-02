# -*- coding: utf-8 -*-
"""11곳 검색용 쇼룸 — 1번 비비드 80073a006b4d (36,838) 기준 동기화 (36,841 → 36,838) + 1081_126 명칭 정리.

저장소 루트에서 실행. 삭제 3건(154_7775·16_8738·99_8248) · 1092_61 c-miu-miu→c-chanel 완전 이동 ·
1081_126 디올 티셔츠→디올 의류 · meta/deleted/edited/ids/moved/ambiguous 갱신 · 청크(c/n/t/pi) 정리 ·
s-* 정리 · build_light.py·build_nav_index.py 재실행 · 정적 /browse/·별칭/컬렉션 페이지 카드·JSON-LD 제거 ·
건수 토큰 갱신 · /p/ 3쪽 제거·관련 목록 갱신 · p/_manifest 정리 · 사이트맵 URL 3개 제거 · /p/1081_126 명칭 정리.
보존: 세일 팝업, robots.txt, 사이트 고유 문구/제목/H1, /kakao/, 금지어 규칙.
"""
import os, re, json, zlib, base64, glob, subprocess, sys, shutil, copy, hashlib, html

SPEC = json.loads(zlib.decompress(base64.b64decode('eNqtV0trHEcQ/ithziOp34+5BcfEAceGEAh4bZqent5HtDuz7MxGwkKQkBxy0CVggggEckjIAx98MIQccsnPieT/kOqeh1aWoxc67E5Xd9dX3dVfVVcfJPWs8UmW1DRJk91ZWfTtws9940EcJZgzI6Xk0IuFUZIqaGltFGEqeRanGph4cDYxSxjVQqANjSzhCBOCNlRDF9JKJ4dpUvo9c2byICk2MWYgbCyiBPH0659Pvnn52eN7IO+DvLflprb0cxDrINo5YIEwCXN//fLfV9/98+ebo6PTH16d/nUM/W7oByEH4d6D9x/dfwjCcxCCL2AZsLdFcMC0aZZ1trOz72aLyXb9fM9Pqm1XLXYIIhQ2JXZmWCLKJaNMGsyYMmT78+UEYG6mqqSght5SFRHDbqXKKKaG30pVYFAVt7PKkTTyVqpcadhwVIUjapIMS6EpYQLhNFl35wcHiNLEwmgCIHIL4S1EPkU84zJDahtgnwDxWqYN1IxMGzgeiHbyx99vvnp98tO3p9+/Pv3x+OSX445xbmtRlW7uVx3l3Lxqpr7uOddPDUR7c/TbyYvfO6J9/PjRvYf3P7kh00B88MEOK6RCytngFoE0oTtusTTgGo0wF5hwKakhghhk0FWevQEinIAASHyHkEwiBpDkDiGxphIg6d1ACqqV4UxjgGR3uErgmQJIfmer1EYIBufdhWEfEBpGIV74bQMiJuY2IPp8vZl53wqFc8n3kkgYhFunXBB3EJKSjd04egVjIkN20FwSxgTsmxkCrrpmDFwNhhGT12T/1WCCE31N3l8GJpmScMlIzK/J+CvAuDRa8mtS/VIsJYGM8GHXJPllYHCnacg+mrJ30BthjdBN6Q3qs6I2U29jZTNUGMMF0BEf5vkCKqPCQGESSps2KBTTvL8lkMIGAnAIgWJWhavgwgJoxkSG5DYYeNLfKS9enB6/fK8LBqh+FtUXYArsLYKtFh4YLHAoxIJljAUNwnhVLdq7Z7YOP+hqqvMR2FQPbQ6tjWBrqg9X1Xp5LjSh79ycq/JC0tSXTWj9mvtxtYJyEgtBBw/2nYzQfqfDPCrhxraLfOihAsMpLnxjgyeaqrHz0KmogpNeFjbWhxeXQfk2YMV1Bl0zCfutA0S/42zEoUZI4Q/D4Xb1YTYiEEMp/KFnvaqzTas4+DgbYWBFCn8KVM/ufYDkMuVcBMD+ALIR1CKpFCoA1t7WVWncuuWsIoIJDpzdm5WNXxm/v/Qu7ogxRtJkPptMG1Ov82A/t5PwqafVel4EaweBOxy846p1GQCZxBKMuPm6cdNuHA/DRGEYzK3bXcLv4jBjh1G5c89BUq2bwYw+m8cjTlX65cw7/w6csIamWnYj8mwESRRWUDVNtehG6TAqFY8OatbLC5gqrAw23q6rLr3d9au6mybOHAA5AibOKzseFo7PhhnHNNqvml6XbziPiWDElkVg2FtLxwrpw7CIct9cxjoRI3rfTG09NSGyc4YtLrwvtCqUo0pxpLlGlLpxjq2T0kuc64K5QuU5LiRc726skaJQaBCoYDfgwnWpMNaC5jrHY8ecpUhyz3PKGcktz6XnGk4HO6dFQTRDUlEoErC2VmjNOPMxznd9Geg/SqhIFQtZJDRoeLqNEp5CVIS8B18ce0gKIQE94Ytiz9OkXC9yv3o8/ggyVP00BmQEeudIQH7WGe4oHhzcWc9gS2lnFk4LpZ1BOBGS/q+pDGs4jaUZz/YNJJr4KgWvQQKW4Y0JidlIElpwkWF4KqKhrSnv24Rh3b5IYUrboLGsIZDJWXRDaEmi2xblcRq0GIrbDS1ORdvi8bSgIXQ0By0de5SBcw9e1qaF0jospH80S8LD9bKMF0gByXts57XvOyIBw/5QisIlNLgPMo4tzdJOQlCEHNl2zGebkrMrICoZBosYceC0iJ2vqr065NjDw/8AqrSS6Q==')).decode('utf-8'))
ROOT = os.getcwd()
D = os.path.join(ROOT, 'data')
KIND = SPEC['kind']
DEL = SPEC['deleted']
DELSET = set(DEL)
MOVE_ID = '1092_61'
RENAME_ID = '1081_126'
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
                break  # 카드 밖(JSON-LD 등) 참조 — 카드 제거 대상 아님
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
    assert meta0['total'] == 36841, meta0['total']
    dlp = os.path.join(D, 'deleted.json')
    dip = os.path.join(D, 'deleted-ids.json')
    edp = os.path.join(D, 'edited.json')
    mvp = os.path.join(D, 'moved.json')
    amp = os.path.join(D, 'ambiguous.json')
    dl = L(dlp); di = L(dip); ed = L(edp); mv = L(mvp); am = L(amp)
    assert len(dl['items']) == SPEC['ids_before'], len(dl['items'])
    assert di['count'] == SPEC['ids_before'] and len(di['ids']) == SPEC['ids_before']
    assert len(ed['items']) == SPEC['edited_before'], len(ed['items'])
    assert len(mv['items']) == SPEC['moved_before'], len(mv['items'])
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

    # ---------- 2) deleted.json ----------
    new_items = []
    for x in SPEC['new_deleted']:
        y = copy.deepcopy(x)
        y['n'] = recs[y['i']]['n']  # 사이트 고유 표기(띄어쓰기) 사용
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

    # ---------- 4) edited.json ----------
    assert '508495' not in ed['items']
    ed['items']['508495'] = copy.deepcopy(SPEC['edited_new'])
    assert ed['items']['511631']['x'] == 'c-miu-miu' and ed['items']['511631']['i'] == MOVE_ID
    ed['items']['511631']['x'] = 'c-chanel'
    ed['items']['511631']['at'] = TS
    ed['updated'] = TS
    dump_like(edp, ed)
    log.append('edited +1(508495) / 511631 x=c-chanel -> %d' % len(ed['items']))

    # ---------- 5) moved.json ----------
    assert not any(x.get('i') == MOVE_ID for x in mv['items'])
    mv['items'] = [copy.deepcopy(SPEC['moved_item'])] + mv['items']
    mv['updated'] = TS
    dump_like(mvp, mv)
    log.append('moved %d -> %d' % (SPEC['moved_before'], len(mv['items'])))

    # ---------- 6) ambiguous.json ----------
    kept = [x for x in am['items'] if x.get('i') not in DELSET]
    assert len(am['items']) - len(kept) == 1 and (len(am['items']) - len(kept)) == 1, (len(am['items']), len(kept))
    assert [x['i'] for x in am['items'] if x.get('i') in DELSET] == ['99_8248']
    am['items'] = kept
    am['updated'] = TS
    dump_like(amp, am)
    log.append('ambiguous %d -> %d' % (SPEC['amb_before'], len(kept)))

    # ---------- 7) c 청크: 삭제 3건 제거 + 1092_61 이동 ----------
    moved_item = None
    removed_c = 0
    moved_out = 0
    for f in c_files:
        arr = L(f)
        base = os.path.basename(f)
        new = []
        for it in arr:
            if it['i'] in DELSET:
                removed_c += 1
                continue
            if it['i'] == MOVE_ID:
                assert base.startswith('c-miu-miu-'), base
                moved_item = it
                moved_out += 1
                continue
            new.append(it)
        if len(new) != len(arr):
            dump_like(f, new)
    assert removed_c == 3, removed_c
    assert moved_out == 1 and moved_item is not None, moved_out

    # 1092_61 새 레코드 (c-chanel)
    mi = copy.deepcopy(moved_item)
    assert mi.get('n') in ('미우미우 의류', '샤넬 의류'), mi.get('n')
    assert mi.get('x') == 'c-miu-miu', mi.get('x')
    assert mi.get('b') in ('MIU MIU', 'CHANEL'), mi.get('b')
    assert mi.get('nd') in ('미우미우 의류', '샤넬 의류'), mi.get('nd')
    assert mi.get('tag') in ('👗Miu Miu', '👗Chanel'), mi.get('tag')
    mi['n'] = '샤넬 의류'
    mi['nd'] = '샤넬 의류'
    mi['b'] = 'CHANEL'
    mi['x'] = 'c-chanel'
    mi['tag'] = '👗Chanel'

    cch = os.path.join(D, 'c', 'c-chanel-0.json')
    arr = L(cch)
    ids = [x['i'] for x in arr]
    assert ids[:3] == ['1092_8', '1092_9', '1092_10'] and ids[4] == '1092_12' and ids[5] == '1091_1', ids[:7]
    arr.insert(5, mi)  # 1번 80073a00 c-chanel-0 과 동일 위치 (1092_12 다음, 1091_1 앞)
    assert [x['i'] for x in arr].index(MOVE_ID) == 5
    dump_like(cch, arr)
    log.append('c: -4 / 1092_61 -> c-chanel[5]')

    # 1081_126 명칭 (c-dior)
    cdior = os.path.join(D, 'c', 'c-dior-0.json')
    arr = L(cdior)
    hit = [x for x in arr if x['i'] == RENAME_ID]
    assert len(hit) == 1
    it = hit[0]
    assert it.get('n') == '디올 티셔츠', it.get('n')
    it['n'] = '디올 의류'
    if it.get('nd') == '디올 티셔츠':
        it['nd'] = '디올 의류'
    dump_like(cdior, arr)
    log.append('c-dior 1081_126 n=%s nd=%s' % (it['n'], it.get('nd')))

    # ---------- 8) n 청크 ----------
    removed_n = 0
    for f in sorted(glob.glob(os.path.join(D, 'n', '*.json'))):
        arr = L(f)
        new = []
        ch = False
        for x in arr:
            if x['i'] in DELSET:
                removed_n += 1
                ch = True
                continue
            if x['i'] == MOVE_ID:
                assert x.get('x') == 'c-miu-miu', x.get('x')
                x['n'] = '샤넬 의류'
                x['nd'] = '샤넬 의류'
                x['b'] = 'CHANEL'
                x['x'] = 'c-chanel'
                x['tag'] = '👗Chanel'
                ch = True
            elif x['i'] == RENAME_ID:
                assert x.get('n') == '디올 티셔츠', x.get('n')
                x['n'] = '디올 의류'
                if x.get('nd') == '디올 티셔츠':
                    x['nd'] = '디올 의류'
                ch = True
            new.append(x)
        if ch:
            dump_like(f, new)
    assert removed_n == 6, removed_n
    log.append('n -6 / 1092_61·1081_126 명칭 갱신')

    # ---------- 9) t 청크 ----------
    def tpath(slug):
        return os.path.join(D, 't', slug + '.json')

    tchan = L(tpath('c-chanel-0'))
    assert '99_8248' in tchan and MOVE_ID not in tchan
    del tchan['99_8248']
    tchan[MOVE_ID] = moved_item['m'][0]
    dump_like(tpath('c-chanel-0'), tchan)

    tmiu = L(tpath('c-miu-miu-0'))
    assert MOVE_ID in tmiu
    del tmiu[MOVE_ID]
    dump_like(tpath('c-miu-miu-0'), tmiu)

    tmon = L(tpath('c-moncler-0'))
    assert '16_8738' in tmon
    del tmon['16_8738']
    dump_like(tpath('c-moncler-0'), tmon)

    twch = L(tpath('w-chanel-0'))
    assert '154_7775' in twch
    del twch['154_7775']
    dump_like(tpath('w-chanel-0'), twch)
    log.append('t: c-chanel 99_8248→1092_61 / c-miu-miu·c-moncler·w-chanel 삭제')

    # ---------- 10) pi 청크 ----------
    removed_pi = 0
    moved_pi = 0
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
        if MOVE_ID in d:
            assert d[MOVE_ID][0] == 'c-miu-miu', d[MOVE_ID]
            d[MOVE_ID] = ['c-chanel'] + d[MOVE_ID][1:]
            moved_pi += 1
            ch = True
        if 'c511631' in d:
            assert d['c511631'][0] == 'c-miu-miu', d['c511631']
            d['c511631'] = ['c-chanel'] + d['c511631'][1:]
            moved_pi += 1
            ch = True
        if ch:
            dump_like(f, d)
    assert removed_pi == 6 and moved_pi == 2, (removed_pi, moved_pi)
    log.append('pi -6 / 1092_61·c511631 -> c-chanel')

    # ---------- 11) s-* 정리 ----------
    s_cl = os.path.join(D, 's-clothes.json')
    rows = L(s_cl)
    new = []
    rm = 0
    for r in rows:
        if r and r[5] in ('16_8738', '99_8248'):
            rm += 1
            continue
        if r and r[5] == RENAME_ID:
            assert r[0] == '디올 티셔츠', r[0]
            r = list(r)
            r[0] = '디올 의류'
        if r and r[5] == MOVE_ID:
            assert r[4] == 'c-miu-miu' and r[0] == '샤넬 의류' and r[1] == 'CHANEL', r[:5]
            r = list(r)
            r[4] = 'c-chanel'
        new.append(r)
    assert rm == 2, rm
    dump_like(s_cl, new)
    log.append('s-clothes -2 / 1081_126→디올 의류 / 1092_61→c-chanel (%d rows)' % len(new))

    s_wa = os.path.join(D, 's-wallet.json')
    rows = L(s_wa)
    new = [r for r in rows if not (r and r[5] == '154_7775')]
    assert len(rows) - len(new) == 1
    assert rows[0] is not None
    dump_like(s_wa, new)
    log.append('s-wallet -1 (%d rows)' % len(new))

    # ---------- 12) meta.json + build_light.py ----------
    mp = os.path.join(D, 'meta.json')
    m = L(mp)
    assert m['total'] == 36841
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
    cch = [c for c in (m.get('categories') or []) if c['slug'] == 'c-chanel']
    assert len(cch) == 1 and cch[0]['count'] == 1343, cch
    dump_like(mp, m)

    r = subprocess.run([sys.executable, 'tools/build_light.py'], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    m = L(mp)
    assert m['total'] == 36838, m['total']
    assert m['light']['sub'] == SPEC['light_sub'], json.dumps(m['light']['sub'], ensure_ascii=False)
    season = m.get('season') or {}
    assert season.get('winter', {}).get('count') == SPEC['winter_expected'], season
    assert season.get('week', {}).get('count') == 1749, season
    assert season.get('holiday', {}).get('count') == 24734, season
    m['updated'] = SPEC['meta']['updated']
    m['light']['tag'] = SPEC['meta']['updated']
    m['season']['week'] = {'count': 1749, 'cut': SPEC['season_cut']}
    m['season']['holiday'] = {'count': 24734}
    dump_like(mp, m)
    log.append('meta 36838 / light.sub 일치 / season=%s' % json.dumps(m.get('season'), ensure_ascii=False))

    # ---------- 13) build_nav_index.py ----------
    navp = os.path.join(ROOT, 'tools', 'build_nav_index.py')
    if os.path.isfile(navp):
        r = subprocess.run([sys.executable, 'tools/build_nav_index.py'], cwd=ROOT, capture_output=True, text=True)
        assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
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
        dump_like(os.path.join(D, 'nx.json'), nx)
        log.append('build_nav_index.py inline (missing in repo)')
    nxp = os.path.join(D, 'nx.json')
    nx = L(nxp)
    assert hashlib.sha256(json.dumps(nx['n'], sort_keys=True).encode()).hexdigest() == SPEC['nx_hash_n']
    assert hashlib.sha256(json.dumps(nx['c'], sort_keys=True).encode()).hexdigest() == SPEC['nx_hash_c']
    nx['updated'] = SPEC['nx_updated']
    dump_like(nxp, nx)
    log.append('nx n rows=%d c rows=%d updated=%s' % (sum(sum(v) for v in nx['n'].values()), sum(sum(v) for v in nx['c'].values()), nx['updated']))

    # ---------- 14) 정적 페이지: 삭제 카드·문자열 제거 ----------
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
    if 'expect' in SPEC:
        ex = SPEC['expect']
        assert len(changed_pages) == ex['clean_pages'], (len(changed_pages), ex['clean_pages'])
        assert t_li == ex['clean_li'], (t_li, ex['clean_li'])
        assert t_card == ex['clean_card'], (t_card, ex['clean_card'])
        assert t_ld == ex['clean_ld'], (t_ld, ex['clean_ld'])

    # ---------- 15) 정적 건수 토큰 갱신 ----------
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
        if 'expect' in SPEC:
            assert counts[a] == SPEC['token_expect'][a], (a, counts[a], SPEC['token_expect'][a])
        assert counts[a] > 0, a
    for p in tok_files:
        s = open(p, encoding='utf-8').read()
        for a, _ in rep:
            assert a not in s, (os.path.relpath(p, ROOT), a)

    # ---------- 16) 1081_126 정적 명칭 정리 ----------
    p1081 = os.path.join(ROOT, 'p', RENAME_ID, 'index.html')
    if SPEC['p1081_do']:
        s = open(p1081, encoding='utf-8').read()
        c1 = s.count('디올 티셔츠'); c2 = s.count('디올티셔츠')
        assert (c1, c2) == tuple(SPEC['p1081_counts']), (c1, c2, SPEC['p1081_counts'])
        s = s.replace('디올 티셔츠', '디올 의류').replace('디올티셔츠', '디올의류')
        assert '디올 티셔츠' not in s and '디올티셔츠' not in s
        put_text(p1081, s)
        log.append('p/1081_126 명칭 디올 의류 (%d+%d)' % (c1, c2))
    else:
        s = open(p1081, encoding='utf-8').read()
        assert '디올 티셔츠' not in s and '디올티셔츠' not in s
        log.append('p/1081_126: 디올 티셔츠 없음 (사이트 고유 표기 유지)')

    fix_browse_cnt = 0
    fix_files = []
    for p in sorted(html_all):
        s = open(p, encoding='utf-8').read()
        if '/p/%s/' % RENAME_ID not in s:
            continue
        if '디올 티셔츠' not in s and '디올티셔츠' not in s:
            continue
        c = 0

        def repl_li(m):
            nonlocal c
            t = m.group(0)
            if '/p/%s/' % RENAME_ID not in t:
                return t
            a = t.count('디올 티셔츠'); b = t.count('디올티셔츠')
            if a or b:
                c += a + b
                t = t.replace('디올 티셔츠', '디올 의류').replace('디올티셔츠', '디올의류')
            return t

        def repl_ld(m):
            nonlocal c
            t = m.group(0)
            if '/p/%s/' % RENAME_ID not in t:
                return t
            a = t.count('디올 티셔츠'); b = t.count('디올티셔츠')
            if a or b:
                c += a + b
                t = t.replace('디올 티셔츠', '디올 의류').replace('디올티셔츠', '디올의류')
            return t

        s = re.sub(r'<li\b[^>]*>(?:(?!</li>).)*?</li>', repl_li, s, flags=re.S)
        s = re.sub(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', repl_ld, s, flags=re.S)
        if c:
            put_text(p, s)
            fix_browse_cnt += c
            fix_files.append((os.path.relpath(p, ROOT), c))
    log.append('browse 1081_126 명칭 정리 %d건 %s' % (fix_browse_cnt, json.dumps(fix_files, ensure_ascii=False)))
    if 'expect' in SPEC:
        assert fix_browse_cnt == SPEC['expect']['fix1081_browse'], (fix_browse_cnt, SPEC['expect']['fix1081_browse'])

    # ---------- 17) /p/ 관련 상품 목록 갱신 ----------
    items = {}
    for f in c_files:
        for it in L(f):
            items[it['i']] = it
    assert not (set(items) & DELSET)
    if KIND == 's2':
        blk = re.compile(r'(<h2>[^<]* 다른 상품</h2>\s*<ul>)(.*?)(</ul>)', re.S)
        item_re = re.compile(r'<li>.*?</li>', re.S)
        sep = ''
        pool_kind = 'bg'
    elif KIND == 's3':
        blk = re.compile(r'(<section class="related">.*?<div class="rgrid">)(.*?)(</div>)', re.S)
        item_re = re.compile(r'<a href="/p/[^"]+/">.*?</a>', re.S)
        sep = ''
        pool_kind = 'b'
    else:
        blk = re.compile(r'(<ul class="rel">)(.*?)(</ul>)', re.S)
        item_re = re.compile(r'<li>.*?</li>', re.S)
        sep = ''
        pool_kind = 'bg'

    pools = {}
    for f in c_files:
        for it in L(f):
            key = it.get('b') if pool_kind == 'b' else (it.get('b'), it.get('g'))
            pools.setdefault(key, []).append(it['i'])

    def make_item(cid):
        ci = items[cid]
        n = ci['n']
        d = ci['d']
        if KIND == 's3':
            return '<a href="/p/%s/"><span>%s</span><span>No.%s</span></a>' % (cid, n, d)
        return '<li><a href="/p/%s/">%s <span>No.%s</span></a></li>' % (cid, n, d)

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
        assert sep.join(lis) == inner, pid
        keep = [l for l in lis if not any('/p/%s/' % i in l for i in DEL)]
        refs = [i for i in DEL if any('/p/%s/' % i in l for l in lis)]
        assert refs, pid
        need = 6 - len(keep)
        self_it = items.get(pid)
        assert self_it is not None, pid
        key = self_it.get('b') if pool_kind == 'b' else (self_it.get('b'), self_it.get('g'))
        pool = pools.get(key)
        assert pool and pid in pool, pid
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

    # ---------- 18) /p/ 삭제 3쪽 제거 ----------
    for i in DEL:
        dd = os.path.join(ROOT, 'p', i)
        assert os.path.isdir(dd), dd
        shutil.rmtree(dd)
    pdirs = [x for x in os.scandir(os.path.join(ROOT, 'p')) if x.is_dir()]
    assert len(pdirs) == 36838, len(pdirs)
    manp = os.path.join(ROOT, 'p', '_manifest.json')
    if os.path.isfile(manp):
        man = L(manp)
        rm = [i for i in DEL if i in man]
        for i in rm:
            del man[i]
        dump_like(manp, man)
        log.append('p/_manifest -%d' % len(rm))
    log.append('p dirs %d' % len(pdirs))

    # ---------- 19) 사이트맵 URL 3개 제거 ----------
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
    assert sm_removed == 3, sm_removed
    tot_locs = 0
    for k in range(1, 8):
        tot_locs += open(os.path.join(ROOT, 'sitemap-%d.xml' % k), encoding='utf-8').read().count('<loc>')
    assert tot_locs == 36839, tot_locs
    for f in sorted(glob.glob(os.path.join(ROOT, 'sitemap*.xml'))):
        s = open(f, encoding='utf-8').read()
        assert not any('/p/%s/' % i in s for i in DEL), f
    log.append('sitemap -3 urls (locs-1..7=%d)' % tot_locs)

    # ---------- 20) 최종 검증 ----------
    for i in DEL:
        assert not os.path.exists(os.path.join(ROOT, 'p', i))
    bad = []
    for p in html_all:
        s = open(p, encoding='utf-8').read()
        if any('/p/%s/' % i in s for i in DEL):
            bad.append(os.path.relpath(p, ROOT))
    assert not bad, bad[:10]
    m = L(mp)
    assert m['total'] == 36838 and m['light']['tag'] == m['updated'] == SPEC['meta']['updated']
    assert len(L(amp)['items']) == 3609
    for k in SPEC['p_fix_ids']:
        s = open(os.path.join(ROOT, 'p', k, 'index.html'), encoding='utf-8').read()
        assert not any('/p/%s/' % i in s for i in DEL), k
    bh = open(os.path.join(ROOT, 'browse', 'index.html'), encoding='utf-8').read()
    assert '36,838' in bh or '36,841' not in bh
    gh = open(os.path.join(ROOT, 'browse', 'g', 'bag', 'index.html'), encoding='utf-8').read()
    assert '15,242' in gh and '"numberOfItems":15242' in gh, 'bag hub'
    ch = open(os.path.join(ROOT, 'browse', 'g', 'clothes', 'index.html'), encoding='utf-8').read()
    assert '5,691' in ch or '5,693' not in ch
    hh = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    assert '1월 9일' in hh and '10%' in hh, 'sale popup'
    print('\n'.join('  - ' + x for x in log))
    print('APPLY OK site=%s total=36838 p=%d' % (SPEC['site'], len(pdirs)))


if __name__ == '__main__':
    main()
