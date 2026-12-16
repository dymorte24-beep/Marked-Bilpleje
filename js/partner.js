// Partnersider for værksteder i partnerpiloten: findbilplejere.dk/partner/<navn>/
// QR-koden på værkstedets gavekort peger på findbilplejere.dk/v/<navn>, som sender videre hertil med ?qr=1.
// Nyt værksted: tilføj det her (navn vises på siden, by = byside-nøgle, ekstra = bilplejerens navn -> ekstra ting).
// "ekstra" må KUN udfyldes, når bilplejeren selv har sagt skriftligt ja.
window.PARTNERE = {
  proeve: { navn: 'dit værksted', by: 'odense', ekstra: {} }
};
(function(){
  var slug = (location.pathname.match(/^\/partner\/([a-z0-9-]+)/) || [])[1];
  var p = slug && window.PARTNERE[slug];
  var content = document.getElementById('cityContent');
  if (!p) { p = { navn: 'dit værksted', by: 'odense', ekstra: {} }; }
  content.dataset.city = p.by;
  document.getElementById('partnerFra').textContent = 'En lille gave fra ' + p.navn;
  var harEkstra = Object.keys(p.ekstra || {}).length > 0;
  document.getElementById('partnerEkstra').hidden = !harEkstra;

  // Tæl besøget én gang pr. besøg (qr = kom via QR-koden)
  try {
    var key = 'fb_partner_' + slug;
    if (slug && !sessionStorage.getItem(key)) {
      sessionStorage.setItem(key, '1');
      var qr = new URLSearchParams(location.search).get('qr') === '1';
      supabase.createClient('https://xeosltdpvkcaudiijtge.supabase.co', 'sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd')
        .from('partner_besog').insert({ partner: slug, qr: qr }).then(function(){});
    }
  } catch (e) {}

  // Vis bilplejerens ekstra ting på kortet, når listen er hentet
  if (harEkstra) {
    new MutationObserver(function(){
      content.querySelectorAll('.card').forEach(function(card){
        var n = card.querySelector('.card-name');
        var t = n && p.ekstra[n.textContent.trim()];
        if (t && !card.querySelector('.ekstra')) {
          var el = document.createElement('div'); el.className = 'ekstra';
          el.textContent = 'Ekstra til værkstedets kunder: ' + t;
          card.querySelector('.card-body').insertBefore(el, card.querySelector('.card-actions'));
        }
      });
    }).observe(content, { childList: true, subtree: true });
  }
})();
