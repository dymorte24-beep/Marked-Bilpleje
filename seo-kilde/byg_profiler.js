// Bygger statiske profilsider for alle godkendte bilplejere, så Google kan
// læse navn, ydelser og kontaktinfo direkte i HTML'en (ikke først efter JavaScript).
//
// Kør fra repoets rod:  node seo-kilde/byg_profiler.js
// Kræver Playwright (findes i GitHub Actions-workflowet "Byg statiske SEO-sider").
//
// Sådan virker det: den fælles skabelon bilpleje/profil.html åbnes i en
// browser for hver bilplejer, præcis som en besøgende ser den. Den færdige
// side gemmes som bilpleje/{by}/{navn}/index.html. Skabelonens JavaScript
// kører stadig, når en besøgende åbner siden, så ændringer i databasen vises
// med det samme. Den statiske udgave opdateres ved næste byg.
// Profilvisninger og Google Analytics blokeres under bygget, så tallene ikke
// bliver forkerte.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROD = path.resolve(__dirname, '..');
const DOMÆNE = 'https://findbilplejere.dk';
const SUPABASE_URL = 'https://xeosltdpvkcaudiijtge.supabase.co';
const SUPABASE_KEY = 'sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd'; // offentlig nøgle, samme som js/main.js
const MARKØR = '<!-- statisk profil: bygget af seo-kilde/byg_profiler.js -->';
const LOKAL = 'http://findbilplejere.local';
const TYPER = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml' };

// ---- Afstande (samme regel som js/geo.js: første ord, laveste postnummer) ----
const slug = t => (t || '').trim().split(/\s+/)[0].toLowerCase().replace(/æ/g, 'e').replace(/ø/g, 'o').replace(/å/g, 'a').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
const post = new Map();
for (const p of JSON.parse(fs.readFileSync(path.join(ROD, 'data/postnumre.json'), 'utf8'))) {
  const k = slug(p.navn);
  if (k && (!post.has(k) || +p.nr < +post.get(k).nr)) post.set(k, p);
}
function km(a, b) {
  const r = x => x * Math.PI / 180;
  const h = Math.sin(r(b.lat - a.lat) / 2) ** 2 + Math.cos(r(a.lat)) * Math.cos(r(b.lat)) * Math.sin(r(b.lng - a.lng) / 2) ** 2;
  return Math.round(6371 * 2 * Math.atan2(Math.sqrt(h), Math.sqrt(1 - h)));
}
const esc = t => String(t ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const ld = o => '<script type="application/ld+json">\n' + JSON.stringify(o, null, 1).replace(/</g, '\\u003c') + '\n</script>\n';

function schema(s, url) {
  const web = s.website ? (/^https?:\/\//.test(s.website) ? s.website : 'https://' + s.website) : null;
  const social = (kind, v) => /^https?:\/\//.test(v) ? v : `https://www.${kind}.com/${v.replace(/^@/, '').replace(/^(www\.)?(instagram|facebook)\.com\//, '')}`;
  // Trustpilot-siden med i sameAs: AI-søgning (ChatGPT m.fl.) lægger vægt på, at samme firma
  // kan genfindes med anmeldelser flere steder på nettet.
  const tp = s.review_visible && /trustpilot\.com/i.test(s.review_url || '') ? s.review_url.replace('/evaluate/', '/review/') : null;
  const sameAs = [web, s.instagram && social('instagram', s.instagram), s.facebook && social('facebook', s.facebook), tp].filter(Boolean);
  // Ingen aggregateRating: Google vil kun have bedømmelser indsamlet på siden selv, ikke fra fx Trustpilot.
  const o = {
    '@context': 'https://schema.org', '@type': 'AutomotiveBusiness', name: s.name, url: DOMÆNE + url,
    address: { '@type': 'PostalAddress', ...(s.address ? { streetAddress: s.address } : {}), addressLocality: s.city, addressCountry: 'DK' },
  };
  if (s.phone) o.telephone = s.phone;
  if (s.hero_image_url) o.image = /^https?:\/\//.test(s.hero_image_url) ? s.hero_image_url : DOMÆNE + '/' + s.hero_image_url.replace(/^\/+/, '');
  if (s.tagline || s.description) o.description = s.tagline || s.description;
  if (s.coverage_areas) o.areaServed = s.coverage_areas;
  if ((s.services || []).length) o.knowsAbout = s.services;
  if (sameAs.length) o.sameAs = sameAs;
  return o;
}

// Bysider vi har (skrives af byg_sider.py), så brødkrummen passer med adressen.
const BYSIDER = (() => { try { return JSON.parse(fs.readFileSync(path.join(ROD, 'seo-kilde/bysider.json'), 'utf8')); } catch (e) { return {}; } })();

function brødkrumme(s, url) {
  const mappe = url.split('/')[2];
  const by = BYSIDER[mappe] ? `Bilpleje ${BYSIDER[mappe]}` : `Bilpleje i ${s.city}`;
  const html = `<a href="/">Forside</a><span class="sep">/</span><a href="/bilpleje/${mappe}/">${esc(by)}</a><span class="sep">/</span>${esc(s.name)}`;
  const schema = { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [
    { '@type': 'ListItem', position: 1, name: 'Forside', item: DOMÆNE + '/' },
    { '@type': 'ListItem', position: 2, name: by, item: `${DOMÆNE}/bilpleje/${mappe}/` },
    { '@type': 'ListItem', position: 3, name: s.name, item: DOMÆNE + url },
  ] };
  return { html, schema };
}

// Titel på højst 60 tegn og beskrivelse på 140–155 tegn (Martins gennemgang, T11).
// Anmeldelser vises kun i titel/beskrivelse, når profilen selv viser dem (komplet profil, synlige, mindst 5).
function anm(s) {
  return s.tier === 'betalt' && s.review_visible && s.review_count >= 5 && s.review_rating ? s : null;
}
function titel(s) {
  const muligheder = [`${s.name} – bilpleje i ${s.city} | FindBilplejere`, `${s.name} i ${s.city} | FindBilplejere`, `${s.name} | FindBilplejere`];
  if (anm(s)) muligheder.unshift(`${s.name} – anmeldelser og bilpleje i ${s.city} | FindBilplejere`, `${s.name} i ${s.city} – anmeldelser | FindBilplejere`, `${s.name} – anmeldelser | FindBilplejere`);
  return muligheder.find(t => t.length <= 60) || muligheder[2];
}
function beskrivelse(s) {
  const yd = (s.services || []).map(x => String(x).toLowerCase());
  const haler = [
    ' Se ydelser, område og kontakt bilplejeren direkte – gratis og uden mellemled på FindBilplejere.dk.',
    ' Se ydelser og område, og kontakt bilplejeren direkte – gratis og uden mellemled.',
    ' Se ydelser, område og kontakt bilplejeren direkte – gratis på FindBilplejere.dk.',
    ' Se ydelser og kontakt bilplejeren direkte – gratis og uden mellemled.',
    ' Se ydelser og kontakt bilplejeren direkte – gratis.',
    ' Kontakt bilplejeren direkte – gratis.',
  ];
  for (let n = Math.min(3, yd.length); n >= 0; n--) {
    const a = anm(s);
    const anmTekst = a ? ` ${String(a.review_rating).replace('.', ',')} af 5 på ${a.review_source || 'Trustpilot'} (${a.review_count} anmeldelser).` : '';
    const start = (n ? `${s.name} i ${s.city}: ${yd.slice(0, n).join(', ')}.` : `${s.name} er en bilplejer i ${s.city}.`) + anmTekst;
    for (const h of haler) {
      const t = start + h;
      if (t.length >= 140 && t.length <= 155) return t;
    }
  }
  // Ingen kombination ramte præcist: tag den længste under 155.
  const t = `${s.name} i ${s.city}: ${yd.slice(0, 3).join(', ')}. Se ydelser og kontakt bilplejeren direkte – gratis.`;
  return t.length <= 155 ? t : t.slice(0, 152).replace(/\s+\S*$/, '') + '…';
}

function nærhed(s, alle) {
  const g = post.get(slug(s.city));
  if (!g) return '';
  const andre = alle.filter(x => x.id !== s.id && x.profile_url && post.get(slug(x.city)))
    .map(x => ({ ...x, _km: km(g, post.get(slug(x.city))) }))
    .sort((a, b) => a._km - b._km).slice(0, 3);
  if (!andre.length) return '';
  const links = andre.map(x => `<a href="/${esc(x.profile_url)}">${esc(x.name)} (${esc(x.city)}${x._km >= 3 ? ', ' + x._km + ' km' : ''})</a>`);
  // Byside-linket følger profilens egen mappe (fx /bilpleje/aarhus/ for en profil i Hasselager),
  // så linket ikke rammer en omdirigering.
  const mappe = s.profile_url.replace(/^\/+/, '').split('/')[1];
  const byNavn = BYSIDER[mappe] || `i ${s.city}`;
  links.push(`<a href="/bilpleje/${esc(mappe)}/">Alle bilplejere ${esc(byNavn)}</a>`);
  return `<div class="profile-section"><h2>Andre bilplejere i nærheden</h2><div class="related-links">${links.join('')}</div></div>`;
}

async function main() {
  const res = await fetch(`${SUPABASE_URL}/rest/v1/shops?select=*&godkendt=eq.true&order=name`, { headers: { apikey: SUPABASE_KEY, Authorization: 'Bearer ' + SUPABASE_KEY } });
  if (!res.ok) throw new Error('Kunne ikke hente bilplejere: ' + res.status);
  const shops = (await res.json()).filter(s => s.profile_url);
  // PROFIL_FLYT='{"bellinge":"odense"}' bygger profilerne i den nye mappe, før
  // databasen er opdateret (bruges, når profiler flyttes til en anden byside).
  const flyt = process.env.PROFIL_FLYT ? JSON.parse(process.env.PROFIL_FLYT) : {};
  const gammel = new Map();
  for (const s of shops) {
    const [, mappe, ...rest] = s.profile_url.replace(/^\/+/, '').split('/');
    if (flyt[mappe]) { const ny = ['bilpleje', flyt[mappe], ...rest].join('/'); gammel.set(ny, s.profile_url); s.profile_url = ny; }
  }
  const skabelon = fs.readFileSync(path.join(ROD, 'bilpleje/profil.html'));

  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.route('**/*', async route => {
    const req = route.request();
    const u = new URL(req.url());
    if (/googletagmanager|google-analytics|doubleclick/.test(u.host)) return route.abort();
    if (u.host.endsWith('supabase.co') && req.method() !== 'GET' && req.method() !== 'OPTIONS') return route.fulfill({ status: 201, body: '' }); // ingen falske profilvisninger
    if (u.host.endsWith('supabase.co') && gammel.size) {
      // Databasen kender stadig den gamle adresse, mens profilen flyttes.
      const pu = u.searchParams.get('profile_url');
      if (pu && gammel.has(pu.replace(/^eq\./, ''))) {
        u.searchParams.set('profile_url', 'eq.' + gammel.get(pu.replace(/^eq\./, '')));
        return route.continue({ url: u.toString() });
      }
    }
    if (u.origin !== LOKAL) return route.continue();
    let fil = path.join(ROD, decodeURIComponent(u.pathname));
    if (/^\/bilpleje\/[^/]+\/[^/]+\/?$/.test(u.pathname)) return route.fulfill({ status: 200, contentType: TYPER['.html'], body: skabelon });
    if (fs.existsSync(fil) && fs.statSync(fil).isDirectory()) fil = path.join(fil, 'index.html');
    if (!fs.existsSync(fil)) return route.fulfill({ status: 404, body: '' });
    route.fulfill({ status: 200, contentType: TYPER[path.extname(fil)] || 'application/octet-stream', body: fs.readFileSync(fil) });
  });

  const lavet = new Set();
  for (const s of shops) {
    const url = '/' + s.profile_url.replace(/^\/+/, '').replace(/\/?$/, '/');
    await page.goto(LOKAL + url, { waitUntil: 'networkidle' });
    await page.waitForSelector('#shopContent h1.pf-name', { timeout: 20000 });
    await page.evaluate(html => { document.getElementById('naerhed').innerHTML = html; }, nærhed(s, shops));
    const krumme = brødkrumme(s, url);
    await page.evaluate(html => { const b = document.getElementById('breadcrumb'); b.innerHTML = html; b.dataset.static = '1'; }, krumme.html);
    let html = '<!DOCTYPE html>\n' + await page.evaluate(() => document.documentElement.outerHTML);
    const t = titel(s);
    const beskr = beskrivelse(s);
    html = html
      .replace(/<title>[\s\S]*?<\/title>/, `<title>${esc(t)}</title>`)
      .replace(/<meta name="description" content="[^"]*"/, `<meta name="description" content="${esc(beskr)}"`)
      .replace('</head>',
        `<link rel="canonical" href="${DOMÆNE}${url}">\n<meta property="og:title" content="${esc(`${s.name} – bilpleje i ${s.city}`)}">\n<meta property="og:description" content="${esc(beskr)}">\n<meta property="og:url" content="${DOMÆNE}${url}">\n<meta property="og:type" content="website">\n${ld(schema(s, url))}${ld(krumme.schema)}</head>`)
      .replace('<html lang="da">', '<html lang="da">\n' + MARKØR)
      .replace(/<!-- Skabelonen er noindex[^>]*-->\n?/, '')
      .replace(/<meta name="robots" content="noindex" id="skabelonNoindex">\n?/, '');
    if (/<meta[^>]*name="robots"[^>]*noindex/i.test(html)) throw new Error('Statisk profil må ikke være noindex: ' + url);
    const ud = path.join(ROD, url, 'index.html');
    fs.mkdirSync(path.dirname(ud), { recursive: true });
    fs.writeFileSync(ud, html);
    lavet.add(path.resolve(ud));
    console.log('skrev', url);
  }
  await browser.close();

  // Slet statiske profiler for bilplejere, der ikke længere er godkendt.
  for (const by of fs.readdirSync(path.join(ROD, 'bilpleje'))) {
    const d = path.join(ROD, 'bilpleje', by);
    if (!fs.statSync(d).isDirectory()) continue;
    for (const navn of fs.readdirSync(d)) {
      const f = path.join(d, navn, 'index.html');
      if (fs.existsSync(f) && !lavet.has(path.resolve(f)) && fs.readFileSync(f, 'utf8').includes(MARKØR)) {
        fs.rmSync(path.join(d, navn), { recursive: true });
        console.log('slettede', path.relative(ROD, path.join(d, navn)));
      }
    }
  }
  fs.writeFileSync(path.join(ROD, 'seo-kilde/profiler.json'), JSON.stringify([...shops].map(s => '/' + s.profile_url.replace(/^\/+/, '').replace(/\/?$/, '/')).sort(), null, 1) + '\n');
}
main().catch(e => { console.error(e); process.exit(1); });
