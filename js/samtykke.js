// Cookiesamtykke (Google Consent Mode v2).
// Google-tagget (Ads + Analytics) hentes FØRST, når den besøgende har klikket "Accepter alle".
// Indtil da sættes ingen Google-cookies, og der sendes ingen kald til Google.
// Valget gemmes i localStorage ('fb_samtykke' = 'ja' | 'nej') og kan ændres via "Cookieindstillinger" i footeren.
(function () {
  var NØGLE = 'fb_samtykke';
  var GTAG_ID = 'AW-18378049298';
  var indlæst = false;

  function hent() { try { return localStorage.getItem(NØGLE); } catch (e) { return null; } }
  function gem(v) { try { localStorage.setItem(NØGLE, v); } catch (e) {} }

  function giv() {
    if (typeof window.gtag === 'function') {
      window.gtag('consent', 'update', {
        ad_storage: 'granted', analytics_storage: 'granted',
        ad_user_data: 'granted', ad_personalization: 'granted'
      });
    }
    if (indlæst) return;
    indlæst = true;
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GTAG_ID;
    document.head.appendChild(s);
  }

  function fjernGoogleCookies() {
    document.cookie.split(';').forEach(function (c) {
      var navn = c.split('=')[0].trim();
      if (/^(_ga|_gid|_gat|_gcl_)/.test(navn)) {
        ['', '; domain=.' + location.hostname, '; domain=' + location.hostname].forEach(function (d) {
          document.cookie = navn + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + d;
        });
      }
    });
  }

  function stil() {
    if (document.getElementById('fb-samtykke-stil')) return;
    var st = document.createElement('style');
    st.id = 'fb-samtykke-stil';
    st.textContent =
      '#fb-samtykke{position:fixed;left:16px;right:16px;bottom:16px;z-index:2147483000;max-width:560px;margin:0 auto;' +
      'background:#131D2E;color:#fff;border-radius:14px;padding:18px 20px;box-shadow:0 10px 30px rgba(0,0,0,.35);' +
      'font:15px/1.5 Inter,system-ui,-apple-system,sans-serif}' +
      '#fb-samtykke h2{font-size:16px;margin:0 0 6px;color:#fff;font-family:inherit;letter-spacing:0;text-transform:none}' +
      '#fb-samtykke p{margin:0 0 12px;color:#e6e9ef}' +
      '#fb-samtykke a{color:#E9C98F;text-decoration:underline}' +
      '#fb-samtykke .fb-knapper{display:flex;gap:10px;flex-wrap:wrap}' +
      '#fb-samtykke button{flex:1 1 140px;min-height:44px;border-radius:10px;border:2px solid #B68B48;background:#B68B48;' +
      'color:#131D2E;font:600 15px Inter,system-ui,sans-serif;cursor:pointer}' +
      '#fb-samtykke button:focus-visible{outline:3px solid #fff;outline-offset:2px}';
    document.head.appendChild(st);
  }

  function luk() {
    var b = document.getElementById('fb-samtykke');
    if (b) b.remove();
  }

  function vis() {
    if (!document.body) return;
    luk();
    stil();
    var b = document.createElement('div');
    b.id = 'fb-samtykke';
    b.setAttribute('role', 'dialog');
    b.setAttribute('aria-labelledby', 'fb-samtykke-titel');
    b.innerHTML =
      '<h2 id="fb-samtykke-titel">Cookies</h2>' +
      '<p>Vi vil gerne bruge cookies fra Google til at måle, hvordan siden bliver brugt, og hvordan vores annoncer virker. ' +
      'Det sker kun, hvis du siger ja. Siden virker fint uden. <a href="/privatlivspolitik.html#cookies">Læs mere</a></p>' +
      '<div class="fb-knapper">' +
      '<button type="button" data-valg="nej">Afvis alle</button>' +
      '<button type="button" data-valg="ja">Accepter alle</button>' +
      '</div>';
    b.addEventListener('click', function (e) {
      var v = e.target && e.target.getAttribute('data-valg');
      if (!v) return;
      gem(v);
      if (v === 'ja') giv(); else fjernGoogleCookies();
      luk();
    });
    document.body.appendChild(b);
  }

  function footerLink() {
    if (document.getElementById('fb-cookie-link')) return;
    var f = document.querySelector('footer');
    if (!f) return;
    var a = document.createElement('a');
    a.id = 'fb-cookie-link';
    a.href = '#';
    a.textContent = 'Cookieindstillinger';
    a.addEventListener('click', function (e) { e.preventDefault(); vis(); });
    f.appendChild(document.createTextNode(' · '));
    f.appendChild(a);
  }

  window.fbCookieIndstillinger = vis;

  // Kørsler fra byggescriptet (headless browser) skal ikke have banner eller link med i den statiske HTML.
  if (navigator.webdriver) return;

  var valg = hent();
  if (valg === 'ja') giv();

  function klar() {
    footerLink();
    if (valg !== 'ja' && valg !== 'nej') vis();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', klar);
  else klar();
})();
