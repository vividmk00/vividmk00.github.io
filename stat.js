/* ============================================================================
   VELVET ARCHIVE 방문 통계 (공용)  —  2026-12-12
   메인 index.html 안에 있던 통계 코드와 '똑같은 규격'으로 동작한다.
     · 같은 저장소(mantledb), 같은 namespace(velvet-stat-4h7q / velvet-stat-4h7q-d{YYYYMMDD})
     · 같은 필드 이름: visitors, src_*, loc_*, p{상품번호}
       (src_*: insta·insta 계정이름(src_ig_*)·kakao·naver·google·linktree·linkfly·direct·etc)
     · 같은 세션 키:  vv_visit · vv_loc · vv_p_{상품번호}
   그래서 손님이 구글 검색으로 /p/{id}/ 에 들어와 '사진 N장 전체 보기'로 /#/p/{id} 에
   넘어가도 같은 세션에서는 방문자·상품 조회가 두 번 세지지 않는다.

   쓰는 곳: /p/<상품id>/index.html (상품 상세 정적 페이지), /browse/<분류>/index.html (목록 정적 페이지)
     <script src="/stat.js" defer></script>  ← 이 한 줄만 넣는다.
   /p/ 페이지에서는 그 상품 조회(p{번호})와 시간별 본 상품 기록('l')까지 남긴다.
   /browse/ 페이지에서는 방문자·유입경로·지역만 센다.

   세지 않는 경우(메인 index.html 과 동일)
     · ?admin=1 로 보는 지은님 화면
     · 검색/미리보기 크롤러·자동화 브라우저 (STAT_BOT_RE, navigator.webdriver 등)
     · ?notrack=1·?test=1·?va_test=1 또는 localStorage va_notrack=1 (검증·테스트)
     · localhost·file:// 미리보기
   API 가 느리거나 실패해도 손님 화면은 기다리지 않는다(모두 비동기, 실패는 조용히 무시).
   ========================================================================== */
(function(){
  'use strict';

  var STAT_API = 'https://mantledb.sh/v2';
  var STAT_NS = 'velvet-stat-4h7q';
  var STAT_DAYKEY = (function(){ try{ return new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0,10).replace(/-/g,''); }catch(e){ return ''; } })();
  var STAT_NS_DAY = STAT_NS + '-d' + STAT_DAYKEY;

  var STAT_BOT_RE = /bot\b|crawl|spider|slurp|mediapartners|adsbot|bingpreview|yandex|baidu|duckduckbot|yeti|daumoa|daumcrawler|facebookexternalhit|kakaotalk-scrap|lighthouse|headlesschrome|phantomjs|puppeteer|playwright|google-inspectiontool|storebot-google|googleother|apis-google|feedfetcher-google|python-requests|go-http-client|google-read-aloud|duplexweb-google|google\s*web\s*light|google-safety|google-cloudvertexbot|page\s*speed|gtmetrix|pingdom|uptimerobot|gptbot|oai-searchbot|chatgpt-user|claudebot|anthropic-ai|perplexitybot|bytespider|semrush|ahrefs|mj12bot|dotbot|petalbot|applebot|amazonbot|meta-externalagent|node-fetch|axios|curl|wget|httpie|scrapy|selenium|webdriver/i;
  var STAT_BOT = (function(){
    try{
      if(navigator.webdriver === true) return true;
      if(window._phantom || window.callPhantom || window.__nightmare || window.__playwright) return true;
      return STAT_BOT_RE.test(String(navigator.userAgent || ''));
    }catch(e){ return false; }
  })();
  /* ---- 통계 제외 플래그 (2026-12-12) ----------------------------------
     지은님 지시 "니가 테스트한거는 집계에 안잡히게해".
     ?notrack=1 · ?test=1 · ?va_test=1 로 들어오면 이 브라우저 세션은
     방문자·유입경로·지역·상품조회·시간별 기록을 하나도 보내지 않는다.
     세션에 표시를 남겨 같은 탭에서 다른 페이지로 넘어가도 계속 제외된다.
     localStorage.getItem('va_notrack')==='1' 이면 그 브라우저는 늘 제외.
     ?admin=1(지은님 화면)도 같은 이유로 제외한다.                        */
  var STAT_NOTRACK = (function(){
    try{
      var q = location.search || '';
      if(/(^|[?&])(?:notrack|test|va_test)=1(?:&|$)/.test(q)){
        try{ sessionStorage.setItem('va_notrack', '1'); }catch(e){}
        try{ localStorage.setItem('va_notrack', '1'); }catch(e){}
        return true;
      }
      if(/(^|[?&])admin=1(?:&|$)/.test(q)) return true;
      if(localStorage.getItem('va_notrack') === '1') return true;
      if(sessionStorage.getItem('va_notrack') === '1') return true;
    }catch(e){}
    return false;
  })();
  var STAT_LIVE = (function(){
    try{
      if(STAT_NOTRACK) return false;
      if(STAT_BOT) return false;
      if(location.protocol !== 'http:' && location.protocol !== 'https:') return false;
      return !/^(localhost|127\.0\.0\.1|0\.0\.0\.0|\[::1\])$/.test(location.hostname);
    }catch(e){ return false; }
  })();

  /* ---------------- 공통 요청 처리 ---------------- */
  function statPost(url, body, method){
    try{
      return fetch(url, { method:method || 'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body || {}), cache:'no-store', keepalive:true });
    }catch(e){ return Promise.reject(e); }
  }
  var STAT_Q = Promise.resolve();
  var STAT_READY = {};
  /* 항목(path 's')의 필드를 +1. 첫 기록이면 빈 항목을 만든 뒤 한 번 더 센다(덮어쓰기 방지). */
  function statInc(ns, field){
    if(!STAT_LIVE || !field) return Promise.resolve();
    var url = STAT_API + '/increment/' + encodeURIComponent(ns) + '/s';
    var body = { key: field, by: 1 };
    function fire(){
      return statPost(url, body).then(function(r){
        if(r && r.status === 404){
          return statPost(STAT_API + '/' + encodeURIComponent(ns) + '/s', {}).then(function(){ return statPost(url, body); });
        }
        return r;
      }).then(function(r){
        if(r && r.ok) STAT_READY[ns] = true;
        return r;
      }).catch(function(){});
    }
    if(STAT_READY[ns]) return fire();
    STAT_Q = STAT_Q.then(fire, fire);
    return STAT_Q;
  }
  /* 오늘 '시간별 본 상품' — path 'l' 에 {HHMMSS_랜덤4: 상품번호} 한 칸을 PATCH(부분 병합)로 더한다. */
  var STAT_LQ = Promise.resolve();
  var STAT_LREADY = {};
  function statStamp(code){
    if(!STAT_LIVE || !code || !STAT_DAYKEY) return Promise.resolve();
    var kst = new Date(Date.now() + 9 * 3600 * 1000);
    function p2(n){ return (n < 10 ? '0' : '') + n; }
    var tm = p2(kst.getUTCHours()) + p2(kst.getUTCMinutes()) + p2(kst.getUTCSeconds());
    var rnd = ('0000' + Math.floor(Math.random() * 10000)).slice(-4);
    var body = {};
    body[tm + '_' + rnd] = String(code);
    var url = STAT_API + '/' + encodeURIComponent(STAT_NS_DAY) + '/l';
    function patch(){ return statPost(url, body, 'PATCH'); }
    function fire(){
      return patch().then(function(r){
        if(r && r.status === 404){
          return statPost(url, {}).then(function(){ return patch(); });
        }
        return r;
      }).then(function(r){
        if(r && r.ok) STAT_LREADY[STAT_NS_DAY] = true;
        return r;
      }).catch(function(){});
    }
    if(STAT_LREADY[STAT_NS_DAY]) return fire();
    STAT_LQ = STAT_LQ.then(fire, fire);
    return STAT_LQ;
  }

  /* ---------------- 유입 경로 (src_*) : 세션당 1번 ---------------- */
  function statQuery(name){
    try{
      var m = new RegExp('[?&]' + name + '=([^&#]*)').exec(location.search || '');
      return m ? decodeURIComponent(m[1].replace(/\+/g, ' ')) : '';
    }catch(e){ return ''; }
  }
  /* 이름표를 키에 넣을 수 있게 소문자 영숫자만 남긴다(한글·공백·기호는 떨어짐). */
  function statSrcSlug(v, max){
    return String(v || '').toLowerCase().replace(/^@+/, '').replace(/[^a-z0-9]/g, '').slice(0, max || 24);
  }
  /* ?from=insta · ?utm_source=kakao 같은 지정값을 표준 키로 바꾼다.
     ① 플랫폼 이름은 고정 키, ② ig_·insta_·instagram: 처럼 앞에 인스타를 붙이면 뒤를 계정 이름으로,
     ③ 그 밖의 이름표는 그대로 인스타 계정 이름표로 본다(지은님이 계정마다 링크에 다는 이름).
     한글만 있는 이름표처럼 키로 쓸 글자가 없으면 기타. */
  function statSrcNorm(v){
    var raw = String(v || '').trim();
    if(!raw) return '';
    var flat = raw.toLowerCase().replace(/[\s._-]+/g, '');
    if(/^(insta|instagram|ig|instastory|instareels|reel|reels|릴스|인스타|인스타그램)$/.test(flat)) return 'insta';
    if(/^(kakao|kakaotalk|kakaostory|katalk|카톡|카카오|카카오톡)$/.test(flat)) return 'kakao';
    if(/^(naver|naverblog|blognaver|네이버|네이버블로그)$/.test(flat)) return 'naver';
    if(/^(google|googlesearch|구글)$/.test(flat)) return 'google';
    if(/^(linktree|linktr|링크트리)$/.test(flat)) return 'linktree';
    if(/^(linkfly|링크플라이)$/.test(flat)) return 'linkfly';
    if(/^(direct|directlink|직접|직접접속)$/.test(flat)) return 'direct';
    var m = /^(?:insta|instagram|ig)[\s._:-]+(.+)$/.exec(raw.toLowerCase());
    if(m && statSrcSlug(m[1])) return 'ig_' + statSrcSlug(m[1]);
    var s = statSrcSlug(raw);
    if(s) return 'ig_' + s;
    return 'etc';
  }
  function statSrcHost(h){
    h = String(h || '').toLowerCase();
    if(!h) return '';
    if(/(^|\.)instagram\.com$|(^|\.)instagr\.am$|(^|\.)ig\.me$/.test(h)) return 'insta';
    if(/(^|\.)kakao\.com$|(^|\.)kakao\.co\.kr$|(^|\.)kakaocorp\.com$|(^|\.)kakao\.link$|(^|\.)kakaotalk\.com$/.test(h)) return 'kakao';
    if(/(^|\.)naver\.com$|(^|\.)naver\.me$|(^|\.)naver\.co\.kr$/.test(h)) return 'naver';
    if(/(^|\.)google\.com$|(^|\.)google\.co\.kr$|(^|\.)googleusercontent\.com$|(^|\.)google\.([a-z]{2,3}\.[a-z]{2})$/.test(h)) return 'google';
    if(/(^|\.)linktr\.ee$|(^|\.)linktree\.com$/.test(h)) return 'linktree';
    if(/(^|\.)linkfly\.to$/.test(h)) return 'linkfly';
    return '';
  }
  /* 판별 순서: ① 링크 파라미터 → ② 앱 UA → ③ referrer → ④ 직접 방문 */
  function statSrcTag(){
    var out = '';
    var q = statQuery('from') || statQuery('utm_source');
    if(q) out = statSrcNorm(q);
    if(!out){
      var ua = '';
      try{ ua = navigator.userAgent || ''; }catch(e){}
      if(/Instagram/i.test(ua)) out = 'insta';
      else if(/KAKAOTALK/i.test(ua)) out = 'kakao';
      else if(/NAVER/i.test(ua)) out = 'naver';
    }
    if(!out){
      var ref = '';
      try{ ref = document.referrer || ''; }catch(e){}
      var rh = '';
      if(ref) rh = String(ref).replace(/^[a-z]+:\/\//i, '').split('/')[0].split('?')[0].toLowerCase();
      if(!rh) out = 'direct';
      else out = statSrcHost(rh) || ((rh === String(location.hostname || '').toLowerCase()) ? 'direct' : 'etc');
    }
    return 'src_' + (out || 'etc');
  }

  /* ---------------- 접속 지역 (loc_*) : 시/도 단위, 세션당 1번 ---------------- */
  function statGeoFetch(url){
    return new Promise(function(resolve){
      var done = false, tid = null, ctl = null;
      function fin(v){
        if(done) return;
        done = true;
        try{ clearTimeout(tid); }catch(e){}
        resolve(v);
      }
      try{
        tid = setTimeout(function(){ fin(null); try{ if(ctl) ctl.abort(); }catch(e){} }, 3000);
        var opt = { cache:'no-store' };
        if(typeof AbortController === 'function'){ ctl = new AbortController(); opt.signal = ctl.signal; }
        fetch(url, opt).then(function(r){ return (r && r.ok) ? r.json() : null; })
          .then(function(j){ fin(j); }).catch(function(){ fin(null); });
      }catch(e){ fin(null); }
    });
  }
  function statLocNorm(s){
    s = String(s || '').toLowerCase();
    if(!s) return '';
    var rules = [
      ['loc_seoul',    /seoul|서울/],
      ['loc_busan',    /busan|pusan|부산/],
      ['loc_daegu',    /daegu|taegu|대구/],
      ['loc_incheon',  /incheon|inchon|인천/],
      ['loc_gwangju',  /gwangju|kwangju|광주/],
      ['loc_daejeon',  /daejeon|taejon|대전/],
      ['loc_ulsan',    /ulsan|울산/],
      ['loc_sejong',   /sejong|세종/],
      ['loc_gyeonggi', /gyeonggi|kyonggi|경기/],
      ['loc_gangwon',  /gangwon|kangwon|강원/],
      ['loc_chungbuk', /chungcheongbuk|chungbuk|chungchongbuk|chungchongpuk|충청북|충북/],
      ['loc_chungnam', /chungcheongnam|chungnam|chungchongnam|충청남|충남/],
      ['loc_jeonbuk',  /jeollabuk|jeonbuk|chollabuk|전라북|전북/],
      ['loc_jeonnam',  /jeollanam|jeonnam|chollanam|전라남|전남/],
      ['loc_gyeongbuk',/gyeongsangbuk|gyeongbuk|kyongsangbuk|kyongsangpuk|경상북|경북/],
      ['loc_gyeongnam',/gyeongsangnam|gyeongnam|kyongsangnam|경상남|경남/],
      ['loc_jeju',     /jeju|cheju|제주/]
    ];
    for(var i=0;i<rules.length;i++){ if(rules[i][1].test(s)) return rules[i][0]; }
    return '';
  }
  function statLocKey(d){
    if(!d) return '';
    var cc = String(d.country_code || d.country || '').toUpperCase();
    var isKR = (cc === 'KR' || cc === 'KOR' || cc === 'SOUTH KOREA' || cc === 'KOREA, REPUBLIC OF');
    if(cc && !isKR) return 'loc_abroad';
    var k = statLocNorm(d.region) || statLocNorm(d.region_name) || statLocNorm(d.area) || statLocNorm(d.city);
    if(k) return k;
    return isKR ? 'loc_kr_etc' : '';
  }
  function statLocOnce(){
    if(!STAT_LIVE) return;
    try{ if(sessionStorage.getItem('vv_loc')) return; sessionStorage.setItem('vv_loc', '1'); }catch(e){ return; }
    statGeoFetch('https://ipapi.co/json/').then(function(d){
      if(d && (d.country_code || d.region || d.city)) return d;
      return statGeoFetch('https://get.geojs.io/v1/ip/geo.json');
    }).then(function(d){
      var k = statLocKey(d);
      if(!k) return;
      statInc(STAT_NS, k);
      statInc(STAT_NS_DAY, k);
    }).catch(function(){});
  }

  /* ---------------- 방문자 : 세션당 1번 ---------------- */
  function statVisitOnce(){
    if(!STAT_LIVE) return;
    try{ if(sessionStorage.getItem('vv_visit')) return; }catch(e){}
    try{ sessionStorage.setItem('vv_visit', '1'); }catch(e){}
    statInc(STAT_NS, 'visitors');
    statInc(STAT_NS_DAY, 'visitors');
    var src = statSrcTag();
    statInc(STAT_NS, src);
    statInc(STAT_NS_DAY, src);
    statLocOnce();
  }

  /* ---------------- 상품 조회 : /p/{id}/ 에서 세션당 상품마다 1번 ----------------
     상품번호는 메인 index.html 과 같은 값(상품 데이터의 상품번호)을 써야
     [📊 방문자 통계] 의 '많이 본 상품'·'시간별 본 상품'에서 이름이 제대로 붙는다.
       ① JSON-LD Product 의 sku/mpn  ② 본문·제목의 No.417925  ③ productID  ④ 주소의 id */
  function statPageCode(){
    var out = '', i, j, o, x, arr;
    try{
      var ls = document.querySelectorAll('script[type="application/ld+json"]');
      for(i=0;i<ls.length;i++){
        o = null;
        try{ o = JSON.parse(ls[i].textContent || ''); }catch(e){ continue; }
        arr = (o && o['@graph']) ? o['@graph'] : [o];
        for(j=0;j<arr.length;j++){
          x = arr[j];
          if(!x || x['@type'] !== 'Product') continue;
          out = String(x.sku || x.mpn || '').trim();
          if(out) return out;
          if(x.productID) out = String(x.productID).trim();
        }
      }
    }catch(e){}
    if(out) return out;
    try{
      var m = /\bNo\.\s*([0-9]{4,8})\b/.exec((document.title || '') + ' ' + ((document.body && document.body.textContent) || ''));
      if(m) return m[1];
    }catch(e){}
    try{
      var pm = /^\/p\/([^\/]+)\//.exec(location.pathname || '');
      if(pm) return decodeURIComponent(pm[1]);
    }catch(e){}
    return '';
  }
  /* 목록·상세가 아닌 곳(다른 상품으로 정리된 noindex 안내 페이지)은 상품 조회로 세지 않는다. */
  function statPageIndexable(){
    try{
      var ms = document.querySelectorAll('meta[name="robots"], meta[name="googlebot"]');
      for(var i=0;i<ms.length;i++){
        if(/noindex/i.test(String(ms[i].getAttribute('content') || ''))) return false;
      }
    }catch(e){}
    return true;
  }
  function statProductCode(code){
    if(!STAT_LIVE || !code) return;
    var flag = 'vv_p_' + code;
    try{ if(sessionStorage.getItem(flag)) return; sessionStorage.setItem(flag, '1'); }catch(e){ return; }
    var field = 'p' + String(code).replace(/[^0-9A-Za-z_-]/g, '');
    statInc(STAT_NS, field);
    statInc(STAT_NS_DAY, field);
    statStamp(code);
  }

  /* ---------------- 실행 ---------------- */
  function statIsAdmin(){
    try{ return /(^|[?&])admin=1(&|$)/.test(location.search || ''); }catch(e){ return false; }
  }
  function statRun(){
    if(statIsAdmin()) return;          /* 지은님 본인 화면은 세지 않는다 */
    statVisitOnce();
    try{
      if(/^\/p\/[^\/]+\/?$/.test(location.pathname || '') && statPageIndexable()){
        var code = statPageCode();
        if(code) statProductCode(code);
      }
    }catch(e){}
  }
  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', statRun, { once:true });
  }else{
    statRun();
  }
})();
