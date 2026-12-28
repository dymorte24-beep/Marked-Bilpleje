// Butikkerne hentes fra Supabase (se admin-panelet) i stedet for at være hardcodet her.
// OBS: rating/anmeldelser/verificeret-mærke vises bevidst IKKE offentligt endnu —
// kun når der findes ægte, kildehenviste tal (fx en rigtig Trustpilot-profil), ikke opfundne.
const SUPABASE_URL = 'https://xeosltdpvkcaudiijtge.supabase.co';
const SUPABASE_KEY = 'sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd';
const db = supabase.createClient(SUPABASE_URL, SUPABASE_KEY);

// Sender hændelser til Google-tagget, hvis det er indlæst på siden (ikke alle sider har det endnu).
// Fejler aldrig højlydt — sporing må ikke kunne vælte den funktion, den sidder på.
function track(name, params){
  if (typeof gtag === 'function') gtag('event', name, params || {});
}

let shops = [];

// Kundens valg i "Sorter efter" og den senest viste liste (så vi kan sortere uden ny søgning).
let sortValg = 'anbefalet';
let sidsteVisning = null;

// Bilplejer der kører ud til kunden (samme regel som søgefilteret "mobil")
function isMobileShop(services){
  return (services || []).some(s => String(s).toLowerCase().includes('mobil'));
}

function formatServicesPreview(services, max = 3){
  const shown = services.slice(0, max);
  const remaining = services.length - shown.length;
  return shown.join(', ') + (remaining > 0 ? ` +${remaining} flere` : '');
}

async function loadShops(){
  if (!document.getElementById('resultsGrid')) return;
  loadGeoData();
  const { data, error } = await db.from('shops').select('*').eq('godkendt', true).order('name');
  if (error) {
    console.error('Kunne ikke hente butikker fra databasen', error);
    return;
  }
  shops = data.map(toBasisView).map(row => ({
    name: row.name,
    komplet: isKomplet(row),
    adActive: row.ad_active,
    adCities: row.ad_cities,
    city: row.city,
    cityKey: row.city_key,
    services: row.services,
    priceFrom: row.price_from,
    priceLevel: row.price_level,
    discount: row.discount,
    verificeret: row.verificeret,
    profileUrl: row.profile_url,
    reviewRating: row.review_rating,
    reviewCount: row.review_count,
    reviewSource: row.review_source,
    reviewVisible: row.review_visible,
    heroImageUrl: row.hero_image_url,
    cardImageUrl: row.card_image_url,
    coverageAreas: row.coverage_areas,
    kunErhverv: row.kun_erhverv,
    phone: row.phone
  }));
  renderShops();
}

function renderShops(list, originName, ads){
  const grid = document.getElementById('resultsGrid');
  if (!grid) return;
  if (!list) list = [...shops].sort((a, b) => (b.komplet - a.komplet) || a.name.localeCompare(b.name, 'da'));
  sidsteVisning = { list, originName, ads };
  ads = ads || [];
  if (ads.length) {
    const adNames = new Set(ads.map(a => a.name));
    list = ads.concat(list.filter(s => !adNames.has(s.name)));
  }
  list = sorterBilplejere(list, sortValg);
  visSortering(list);
  if (list.length === 0) {
    grid.innerHTML = '<p class="empty-state">Ingen bilplejere fundet endnu — vi udvider løbende med flere byer og bilplejere.</p>';
    return;
  }
  const fallbackIcon = '<div class="card-media-fallback"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="10" r="6"/><path d="M20 20l-5.5-5.5"/></svg></div>';
  grid.innerHTML = list.map((shop, i) => `
    <div class="card${shop._ad ? ' card-ad' : ''}" style="animation-delay:${Math.min(i, 8) * 40}ms">
      ${shop.profileUrl ? `<a class="card-link-overlay" href="${shop.profileUrl}" aria-label="Se profil for ${shop.name}"></a>` : ''}
      ${(shop.cardImageUrl || shop.heroImageUrl) ? `<img class="card-media" src="${fbBillede(shop.cardImageUrl || shop.heroImageUrl, 160)}" alt="" width="72" height="72" loading="lazy" decoding="async">` : fallbackIcon}
      <div class="card-body">
        <div class="card-title-row">
          <div class="card-name">${shop.name}</div>
          ${shop._distanceKm != null ? `<div class="card-distance">${afstandTekst(shop._distanceKm, originName)}</div>` : ''}
        </div>
        ${(shop.reviewRating && shop.reviewCount && shop.reviewVisible !== false) ? `<div class="card-rating"><span class="card-rating-stars" aria-hidden="true">★</span> ${shop.reviewRating} <span class="card-rating-count">(${shop.reviewCount} anmeldelser${shop.reviewSource ? ' på ' + shop.reviewSource : ''})</span></div>` : ''}
        <div class="card-meta">${shop.city} · ${formatServicesPreview(shop.services)}</div>
        ${(shop._distanceKm > 10 && shop.coverageAreas && shop.coverageAreas.length <= 40) ? `<div class="card-coverage-note">Dækker ${shop.coverageAreas}</div>` : ''}
        <div class="card-tags">
          ${shop.kunErhverv ? `<span class="pill erhverv">Kun erhverv</span>` : ''}
          ${isMobileShop(shop.services) ? `<span class="pill mobil">Kommer ud til dig</span>` : ''}
          ${shop._ad ? `<span class="pill annonce">Annonce</span>` : ''}
          ${shop.verificeret ? `<span class="pill verified">Verificeret</span>` : ''}
          ${shop.priceLevel ? `<span class="pill">${priceLevelHtml(shop.priceLevel)} ${PRICE_LEVEL_NAMES[shop.priceLevel]}</span>` : ''}
        </div>
        <div class="card-actions">
          ${shop.profileUrl ? `<a class="card-see-more" href="${shop.profileUrl}">Se mere</a>` : ''}
          ${shop.phone ? `<a class="card-call" href="tel:${String(shop.phone).replace(/\s/g, '')}" onclick='trackContact(${JSON.stringify(shop.name).replace(/'/g, "&#39;")}, "phone")'>Ring</a>` : ''}
        </div>
      </div>
    </div>
  `).join('');
}
loadShops();

// City/service filter
function normalizeCity(str){
  return str.toLowerCase().replace(/æ/g,'e').replace(/ø/g,'o').replace(/å/g,'a');
}

async function filterCards(){
  const cityRaw = document.getElementById('citySearch').value.trim();
  const service = document.getElementById('serviceSearch').value.trim().toLowerCase();
  const grid = document.getElementById('resultsGrid');

  const placeEl = document.getElementById('placeSearch');
  const onlyMobile = placeEl && placeEl.value === 'mobil';
  let list = shops.filter(shop => service === 'alle ydelser' || shop.services.some(s => s.toLowerCase().includes(service)));
  if (onlyMobile) list = list.filter(shop => isMobileShop(shop.services));
  let originName = '';
  let ads = [];

  if (cityRaw) {
    await loadGeoData();
    const origin = geoResolve(cityRaw);
    if (origin) {
      // Ægte km-afstand: viser altid de nærmeste butikker, også uden for søgt by
      // (fx en butik der dækker "hele Nordjylland" ved søgning på en anden Nordjylland-by).
      originName = origin.navn;
      ads = pickAds(list, origin, cityRaw);
      if (ads.length) track('ad_impression', { search_term: cityRaw, shops: ads.map(a => a.name).join(', ') });
      list = list
        .map(shop => {
          const shopPoint = geoResolve(shop.city);
          return { ...shop, _distanceKm: shopPoint ? geoDistanceKm(origin, shopPoint) : null };
        })
        // Komplette profiler rykkes op i forhold til basisprofiler i nogenlunde samme afstand
        // (10 km forspring), men en butik langt væk slår aldrig en, der ligger lige ved siden af.
        .sort((a, b) => ((a._distanceKm ?? Infinity) - (a.komplet ? 10 : 0)) - ((b._distanceKm ?? Infinity) - (b.komplet ? 10 : 0)));
    } else {
      // Ukendt by/postnummer — falder tilbage til simpelt tekst-match på bynavn.
      const cityNorm = normalizeCity(cityRaw);
      list = list.filter(shop => normalizeCity(shop.city).includes(cityNorm));
    }
  }

  if (list.length === 0) {
    if (grid) grid.innerHTML = '';
    visSortering(list);
  } else {
    renderShops(list, originName, ads);
  }
  const noResults = document.getElementById('noResults');
  if (noResults) noResults.style.display = list.length === 0 ? 'block' : 'none';
  track('search', { search_term: cityRaw, service, place: onlyMobile ? 'mobil' : 'alle', results_count: list.length });
  // Gemmes også i egen tabel, så statistik-appen kan vise hvilke byer folk søger i.
  db.from('soegninger').insert({ by: cityRaw.slice(0, 80) || null, ydelse: service.slice(0, 80) || null, antal_resultater: list.length }).then(({ error }) => {
    if (error) console.error('Kunne ikke logge søgning', error);
  });
}

// "Sorter efter" over listen. "Nærmest først" kræver en by i søgningen — ellers vises en lille hjælpetekst.
function visSortering(list){
  const holder = document.getElementById('sortBar');
  if (!holder) return;
  if (list.length < 2) { holder.innerHTML = ''; return; }
  holder.innerHTML = sortBarHtml(list.length, sortValg);
  const harAfstand = list.some(s => s._distanceKm != null);
  holder.querySelector('.sort-hint').hidden = !(sortValg === 'afstand' && !harAfstand);
  holder.querySelector('.sort-select').addEventListener('change', e => {
    sortValg = e.target.value;
    track('sortering', { valg: sortValg });
    if (sidsteVisning) renderShops(sidsteVisning.list, sidsteVisning.originName, sidsteVisning.ads);
    const nyt = holder.querySelector('.sort-select');
    if (nyt) nyt.focus();
  });
}

// Søgning fra toppen: filtrér og rul ned til resultaterne.
async function heroSearch(){
  await filterCards();
  const target = document.getElementById('search');
  if (target) target.scrollIntoView({ behavior: 'smooth' });
}


// Direkte kontakt (ring / mail / hjemmeside). FindBilplejere er et katalog, ikke mellemled:
// kunden kontakter butikken direkte. Hvert klik logges i `butik_klik`, så butikken kan se
// i statistikken, hvor mange kunder siden har sendt videre til dem.
function trackContact(shopName, method){
  track('contact_click', { shop_name: shopName, method });
  db.from('butik_klik').insert({ butik: shopName, metode: method || null, kilde: window.fbKilde ? window.fbKilde() : null }).then(({ error }) => {
    if (error) console.error('Kunne ikke logge klik', error);
  });
}

// Lead form -> Netlify Forms (AJAX submit, no page reload)
function handleLeadSubmit(e){
  e.preventDefault();
  const form = e.target;
  const submitBtn = form.querySelector('button[type="submit"]');
  submitBtn.disabled = true;
  submitBtn.textContent = 'Sender...';

  const body = new URLSearchParams(new FormData(form)).toString();

  fetch('/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body
  })
    .then(res => {
      if (!res.ok) throw new Error('Netlify svarede med status ' + res.status);
      window.location.href = 'tak.html?type=butik';
    })
    .catch(() => {
      submitBtn.disabled = false;
      submitBtn.textContent = 'Send og hør mere';
      let err = form.querySelector('.lead-error');
      if (!err) {
        err = document.createElement('p');
        err.className = 'lead-error';
        form.appendChild(err);
      }
      err.textContent = 'Der gik noget galt. Prøv igen om lidt.';
    });
}


// "Populære byer"-knapperne: tæl klik, så de kan ses i admin → Statistik.
// Gemmes i soegninger med ydelse = 'by-knap' (tælles IKKE med som almindelige søgninger).
// keepalive gør, at klikket når frem, selvom siden skifter med det samme.
document.querySelectorAll('[data-byknap]').forEach(a => a.addEventListener('click', () => {
  const by = a.dataset.byknap;
  track('byknap_klik', { by });
  try {
    fetch(SUPABASE_URL + '/rest/v1/soegninger', {
      method: 'POST', keepalive: true,
      headers: { apikey: SUPABASE_KEY, Authorization: 'Bearer ' + SUPABASE_KEY, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
      body: JSON.stringify({ by, ydelse: 'by-knap' })
    }).catch(() => {});
  } catch (e) {}
}));
