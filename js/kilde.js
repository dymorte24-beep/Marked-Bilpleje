// Husker hvor den besøgende kom fra (Google-annonce, Google, TikTok osv.) i dette besøg,
// så kontaktklik og profilvisninger kan tælles pr. kilde i Statistik-fanen.
(function(){
  var KEY = 'fb_kilde';
  function find(){
    var p = new URLSearchParams(location.search);
    if (p.get('gclid') || p.get('gbraid') || p.get('wbraid') || (p.get('utm_source') === 'google' && /cpc|ppc|paid/.test(p.get('utm_medium') || ''))) return 'Google-annonce';
    var u = (p.get('utm_source') || '').toLowerCase();
    var ref = '';
    try { ref = document.referrer ? new URL(document.referrer).hostname.toLowerCase() : ''; } catch (e) {}
    var s = u || ref;
    // Værksteder i partnerpiloten: første side er /partner/<navn>/ (via QR-koden /v/<navn>)
    var pm = location.pathname.match(/^\/partner\/([a-z0-9-]+)/);
    if (pm) return 'Værksted: ' + pm[1];
    // Udlejere/forhandlere linker til findbilplejere.dk/leasing fra deres afleveringsmail/FAQ.
    // Klik fra en mail har ofte ingen henviser, så første besøg direkte på /leasing tælles også som partner
    // (men ikke når besøget kommer fra en søgemaskine eller et socialt medie).
    if (/partner|leasing/.test(u)) return 'Leasing-partner';
    if (!u && /^\/leasing/.test(location.pathname) && ref !== location.hostname &&
        !/google\.|bing|duckduckgo|yahoo|ecosia|tiktok|instagram|facebook|fb\.|messenger/.test(ref)) return 'Leasing-partner';
    if (!s || ref === location.hostname) return u ? u : 'Direkte';
    if (/deling/.test(u)) return 'Bilplejer delte';
    if (/google\./.test(s) || s === 'google') return 'Google';
    if (/tiktok/.test(s)) return 'TikTok';
    if (/instagram/.test(s)) return 'Instagram';
    if (/facebook|fb\.|^fb$|messenger/.test(s)) return 'Facebook';
    if (/bing|duckduckgo|yahoo|ecosia/.test(s)) return 'Anden søgemaskine';
    if (/mail|newsletter|nyhedsbrev/.test(s)) return 'Mail';
    return 'Anden side';
  }
  try {
    var cur = sessionStorage.getItem(KEY);
    var now = find();
    // Første side i besøget bestemmer kilden. En ny annonce-/kampagnelink overskriver dog.
    if (!cur || (now !== 'Direkte' && now !== cur && /[?&](gclid|gbraid|wbraid|utm_source)=/.test(location.search))) sessionStorage.setItem(KEY, now);
    // Tæl ét besøg pr. session fra Google (gratis søgning eller annonce), så "Besøg fra Google i dag"
    // kan vises i Statistik-fanen. Gemmes i soegninger med ydelse 'google-besoeg' og by = landingssiden.
    if (!cur && (now === 'Google' || now === 'Google-annonce') && !sessionStorage.getItem('fb_google_besoeg')) {
      sessionStorage.setItem('fb_google_besoeg', '1');
      var k = 'sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd';
      fetch('https://xeosltdpvkcaudiijtge.supabase.co/rest/v1/soegninger', {
        method: 'POST', keepalive: true,
        headers: { apikey: k, Authorization: 'Bearer ' + k, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
        body: JSON.stringify({ by: location.pathname, ydelse: now === 'Google' ? 'google-besoeg' : 'google-annonce-besoeg' })
      }).catch(function(){});
    }
  } catch (e) {}
  window.fbKilde = function(){ try { return sessionStorage.getItem(KEY) || 'Direkte'; } catch (e) { return null; } };
  // Kontaktklik ("Ring" på kortene) på sider uden js/main.js. main.js har sin egen
  // trackContact, som erstatter denne, hvor den er indlæst. Logges i butik_klik.
  window.trackContact = function(shopName, method){
    try {
      if (typeof gtag === 'function') gtag('event', 'contact_click', { shop_name: shopName, method: method });
      var k = 'sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd';
      fetch('https://xeosltdpvkcaudiijtge.supabase.co/rest/v1/butik_klik', {
        method: 'POST', keepalive: true,
        headers: { apikey: k, Authorization: 'Bearer ' + k, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
        body: JSON.stringify({ butik: shopName, metode: method || null, kilde: window.fbKilde() })
      }).catch(function(){});
    } catch (e) {}
  };
})();
