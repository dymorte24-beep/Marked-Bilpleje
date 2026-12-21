// Statistik-fanen i admin-panelet. Bruger `db` fra admin-siden (samme login).
// TikTok-tallene fyldes i tiktok_dag/tiktok_videoer af en daglig planlagt opgave (Metricool -> Supabase).
// Google-tallene fyldes i google_dag/google_soegeord af en daglig planlagt opgave (Search Console via Windsor.ai -> Supabase).
// Google Ads-tallene fyldes i google_ads_dag/google_ads_soegeord af samme opgave (Google Ads via Windsor.ai -> Supabase).
let days = 30;          // længden på den valgte periode (i dage)
let statLoaded = false;
// Valgt periode: enten "de sidste X dage" (chips) eller et udsnit valgt på tidslinjen.
let pick = null;        // { start:Date, end:Date (ikke medregnet) } fra tidslinjen, ellers null
let gran = localStorage.getItem('statGran') || 'dag'; // dag | uge | maaned: tidslinje + søjler
let curStart, curEnd;   // den periode, der vises nu (end er ikke medregnet)
const inCur = d => { const x = new Date(d); return x >= curStart && x < curEnd; };
const MONTHS = ['jan','feb','mar','apr','maj','jun','jul','aug','sep','okt','nov','dec'];
const MONTHS_LONG = ['januar','februar','marts','april','maj','juni','juli','august','september','oktober','november','december'];

const fmt = n => (n ?? 0).toLocaleString('da-DK');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const dayKey = d => { const x = new Date(d); return x.getFullYear() + '-' + String(x.getMonth()+1).padStart(2,'0') + '-' + String(x.getDate()).padStart(2,'0'); };
const shortDate = key => { const [y,m,d] = key.split('-'); return `${+d}/${+m}`; };
const METHOD_NAMES = { phone:'Ring', call:'Ring', tel:'Ring', email:'Mail', mail:'Mail', website:'Hjemmeside', sms:'SMS', facebook:'Facebook', instagram:'Instagram', maps:'Rutevejledning', directions:'Rutevejledning' };

// ---------- Data ----------
// Den samme TikTok-video kan stå flere gange i tiktok_videoer (Metricool har skiftet link-format,
// fx med og uden ?utm_...). Vi tæller hver video én gang ud fra video-id'et og bruger den nyeste række.
function uniqVideos(rows){
  const m = new Map();
  (rows || []).forEach(v => {
    const id = ((v.url || '').match(/video\/(\d+)/) || [])[1] || v.url;
    const cur = m.get(id);
    if (!cur || (v.opdateret || '') > (cur.opdateret || '')) m.set(id, v);
  });
  return [...m.values()].sort((a, b) => (b.udgivet || '').localeCompare(a.udgivet || ''));
}

// Supabase giver højst 1000 rækker ad gangen, så vi henter i bidder.
async function fetchAll(table, cols, since){
  let out = [], from = 0;
  while (true) {
    const { data, error } = await db.from(table).select(cols).gte('created_at', since).lt('created_at', curEnd.toISOString()).order('created_at').range(from, from + 999);
    if (error) throw error;
    out = out.concat(data); if (data.length < 1000) break; from += 1000;
  }
  return out;
}

function dayList(){
  const list = [];
  for (let d = new Date(curStart); d < curEnd; d = addDays(d, 1)) list.push(dayKey(d));
  return list;
}
// Lægger dagene sammen til uger eller måneder, når det er valgt.
function group(points){
  if (gran === 'dag') return points;
  const out = [], idx = {};
  points.forEach(p => {
    const d = new Date(p.key + 'T12:00:00');
    let k, label;
    if (gran === 'uge') { const [y, w] = isoWeek(d); k = y + '-U' + w; label = 'Uge ' + w; }
    else { k = d.getFullYear() + '-' + d.getMonth(); label = MONTHS[d.getMonth()] + (d.getFullYear() !== new Date().getFullYear() ? ' ' + String(d.getFullYear()).slice(2) : ''); }
    if (!(k in idx)) { idx[k] = out.length; out.push({ key:p.key, label, value:0 }); }
    out[idx[k]].value += p.value;
  });
  return out;
}
function isoWeek(d){
  const t = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
  const wd = t.getUTCDay() || 7; t.setUTCDate(t.getUTCDate() + 4 - wd);
  const y = t.getUTCFullYear();
  return [y, Math.ceil(((t - Date.UTC(y, 0, 1)) / 864e5 + 1) / 7)];
}
function weekMonday(y, w){ const j4 = new Date(y, 0, 4); return addDays(j4, -((j4.getDay() || 7) - 1) + (w - 1) * 7); }
function perDay(rows, keys, field='created_at'){
  const m = Object.fromEntries(keys.map(k => [k, 0]));
  rows.forEach(r => { const k = dayKey(r[field]); if (k in m) m[k]++; });
  return keys.map(k => ({ key:k, value:m[k] }));
}
function splitPeriods(rows, startCur){
  const cur = [], prev = [];
  rows.forEach(r => { const d = new Date(r.created_at); if (d >= curEnd) return; (d >= startCur ? cur : prev).push(r); });
  return { cur, prev };
}
// Hvornår vi begyndte at tælle hver ting. Hvis den forrige periode starter før det,
// er den ikke fuld, og en procent bliver misvisende (fx +4000 % mod 5 visninger).
const COUNT_START = { googlebesoeg:'2026-12-20', site:'2026-11-10', byknap:'2026-11-12', leasing:'2026-11-28', google:'2026-10-12', ads:'2026-11-17' };
let startPrevCur = null;
function delta(cur, prev, from){
  if (from && startPrevCur && startPrevCur < new Date(from + 'T00:00:00')) {
    if (!cur) return '';
    return `Ingen fuld sammenligning endnu (tælles fra ${shortDate(from)})`;
  }
  if (!prev && !cur) return '';
  if (!prev) return `<span class="st-delta up">nyt</span> ift. ${prevLabel()}`;
  const p = Math.round((cur - prev) / prev * 100);
  return `<span class="st-delta ${p >= 0 ? 'up' : 'down'}">${p >= 0 ? '▲' : '▼'} ${Math.abs(p)}%</span> ift. ${prevLabel()}`;
}

function prevLabel(){ return days === 1 ? 'dagen før' : `de ${days} dage før`; }

// Finder den periode, der skal vises. Fremtidige dage tæller ikke med, så "denne måned"
// sammenlignes med lige så mange dage lige før.
function setPeriod(){
  const tomorrow = new Date(); tomorrow.setHours(0,0,0,0); tomorrow.setDate(tomorrow.getDate() + 1);
  if (pick) { curStart = new Date(pick.start); curEnd = new Date(Math.min(pick.end, tomorrow)); }
  else { curEnd = tomorrow; curStart = addDays(tomorrow, -days); }
  days = Math.max(1, Math.round((curEnd - curStart) / 864e5));
}
const addDays = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };

async function loadStatistik(){
  document.getElementById('stUpdated').textContent = 'Henter tal…';
  setPeriod(); renderTimeline();
  const startCur = curStart;
  const startPrev = addDays(startCur, -days);
  startPrevCur = startPrev;
  const sinceIso = startPrev.toISOString();
  try {
    const [views, clicks, searches, shopsRes, tkDays, tkVideos, gDays, gWords, tkPeriod, adDays, adWords] = await Promise.all([
      fetchAll('profil_visninger', 'butik, kilde, created_at', sinceIso),
      fetchAll('butik_klik', 'butik, metode, kilde, created_at', sinceIso),
      fetchAll('soegninger', 'by, ydelse, created_at', sinceIso),
      db.from('shops').select('name, city, godkendt, tier, ad_active'),
      db.from('tiktok_dag').select('*').gte('dato', dayKey(startPrev)).order('dato'),
      db.from('tiktok_videoer').select('*').order('udgivet', { ascending:false }).limit(60),
      db.from('google_dag').select('*').gte('dato', dayKey(startPrev)).order('dato'),
      db.from('google_soegeord').select('*').order('visninger', { ascending:false }).limit(15),
      db.from('tiktok_videoer').select('url, udgivet, visninger, opdateret').gte('udgivet', sinceIso).lt('udgivet', curEnd.toISOString()),
      db.from('google_ads_dag').select('*').gte('dato', dayKey(startPrev)).order('dato'),
      db.from('google_ads_soegeord').select('*').order('visninger', { ascending:false }).limit(60)
    ]);
    const shops = shopsRes.data || [];
    const isByknap = r => r.ydelse === 'by-knap';
    const isLeasing = r => (r.ydelse || '').startsWith('leasing-');
    const isGoogleBesoeg = r => r.ydelse === 'google-besoeg' || r.ydelse === 'google-annonce-besoeg';
    const V = splitPeriods(views, startCur), C = splitPeriods(clicks, startCur), S = splitPeriods(searches.filter(r => !isByknap(r) && !isLeasing(r) && !isGoogleBesoeg(r)), startCur);
    const LB = splitPeriods(searches.filter(r => r.ydelse === 'leasing-besoeg'), startCur);
    const LS = splitPeriods(searches.filter(r => r.ydelse === 'leasing-soeg'), startCur);
    const B = splitPeriods(searches.filter(isByknap), startCur);
    const tk = tkDays.data || [];
    const lastKey = dayKey(addDays(curEnd, -1));
    const tkCur = tk.filter(d => d.dato >= dayKey(startCur) && d.dato <= lastKey), tkPrev = tk.filter(d => d.dato < dayKey(startCur));
    const sum = (a, f) => a.reduce((s, x) => s + (x[f] || 0), 0);
    const lastWith = (a, f) => { for (let i = a.length - 1; i >= 0; i--) if (a[i][f] != null) return a[i][f]; return null; };

    const active = shops.filter(s => s.godkendt);
    const komplet = active.filter(s => s.tier === 'betalt').length;
    const ads = active.filter(s => s.ad_active).length;
    const g = gDays.data || [];
    const gCur = g.filter(d => d.dato >= dayKey(startCur) && d.dato <= lastKey), gPrev = g.filter(d => d.dato < dayKey(startCur));
    const avgPos = a => { const w = a.filter(d => d.position != null && d.visninger); const v = sum(w, 'visninger'); return v ? w.reduce((s, d) => s + d.position * d.visninger, 0) / v : null; };
    const gPos = avgPos(gCur), gPosPrev = avgPos(gPrev);
    // Metricool giver ikke daglige visninger for TikTok-kontoen (altid 0), men den giver
    // visninger pr. video. Derfor tæller vi visningerne på de videoer, der er lagt op i perioden.
    const tkVids = uniqVideos(tkPeriod.data);
    const vidCur = tkVids.filter(v => inCur(v.udgivet)), vidPrev = tkVids.filter(v => new Date(v.udgivet) < startCur);
    const useVideos = sum(tk, 'visninger') === 0 && tkVids.length > 0;
    const tkViewsCur = useVideos ? sum(vidCur, 'visninger') : sum(tkCur, 'visninger');
    const tkViewsPrev = useVideos ? sum(vidPrev, 'visninger') : sum(tkPrev, 'visninger');
    const followers = lastWith(tk.filter(d => d.dato <= dayKey(addDays(curEnd, -1))), 'foelgere');
    const followersPrev = lastWith(tkPrev, 'foelgere');


    // Besøg fra Google i dag (tælles af js/kilde.js: ét pr. besøg, gratis søgning + annonce)
    const gb = searches.filter(isGoogleBesoeg);
    const todayKey = dayKey(new Date()), yKey = dayKey(new Date(Date.now() - 864e5));
    const gbToday = gb.filter(r => dayKey(r.created_at) === todayKey);
    const gbY = gb.filter(r => dayKey(r.created_at) === yKey).length;
    const gbAd = gbToday.filter(r => r.ydelse === 'google-annonce-besoeg').length;
    const gbPeriod = gb.filter(r => inCur(r.created_at)).length;
    const gbTile = { lbl:'Besøg fra Google i dag', val:gbToday.length, accent:true,
      sub: gb.length ? `I går: ${fmt(gbY)} · valgt periode: ${fmt(gbPeriod)}${gbAd ? ` · ${gbAd} fra annoncer i dag` : ''}` : `Tælles fra ${shortDate(COUNT_START.googlebesoeg)}` };

    document.getElementById('tiles').innerHTML = [
      { lbl:'Aktive bilplejere', val:active.length, sub:`${komplet} komplet · ${active.length - komplet} basis · ${ads} annonce${ads === 1 ? '' : 'r'}`, accent:true },
      { lbl:'Profilvisninger', val:V.cur.length, sub:delta(V.cur.length, V.prev.length, COUNT_START.site) },
      { lbl:'Kontaktklik', val:C.cur.length, sub:delta(C.cur.length, C.prev.length, COUNT_START.site) },
      { lbl:'Søgninger', val:S.cur.length, sub:delta(S.cur.length, S.prev.length, COUNT_START.site) },
      { lbl:'Klik på by-knapper', val:B.cur.length, sub:delta(B.cur.length, B.prev.length, COUNT_START.byknap) || 'Tælles fra i dag' },
      gbTile,
      { lbl:'Klik fra Google', val:sum(gCur, 'klik'), sub:g.length ? delta(sum(gCur, 'klik'), sum(gPrev, 'klik'), COUNT_START.google) : 'Venter på første tal' },
      { lbl:'Visninger på Google', val:sum(gCur, 'visninger'), sub:g.length ? delta(sum(gCur, 'visninger'), sum(gPrev, 'visninger'), COUNT_START.google) : 'Venter på første tal' },
      { lbl:'Placering på Google', val:gPos != null ? Math.round(gPos) : '–', sub:gPos != null ? (gPosPrev != null ? `${gPos <= gPosPrev ? '<span class="st-delta up">▲ bedre</span>' : '<span class="st-delta down">▼ dårligere</span>'} end ${prevLabel()} (${Math.round(gPosPrev)})` : 'Gennemsnit. Lavere tal er bedre') : 'Venter på første tal' },
      { lbl:'TikTok-visninger', val:tkViewsCur, sub:(tk.length || tkVids.length) ? (useVideos ? `på ${vidCur.length} videoer lagt op i perioden` : delta(tkViewsCur, tkViewsPrev)) : 'Venter på første tal', accent:true },
      { lbl:'TikTok-følgere', val:followers ?? 0, sub:followersPrev != null && followers != null ? `${followers - followersPrev >= 0 ? '+' : ''}${fmt(followers - followersPrev)} i perioden` : 'I alt', accent:true }
    ].map(t => `<div class="st-tile${t.accent ? ' st-accent' : ''}"><div class="st-lbl">${t.lbl}</div><div class="st-val">${typeof t.val === 'number' ? fmt(t.val) : t.val}</div><div class="st-sub">${t.sub || '&nbsp;'}</div></div>`).join('');

    const keys = dayList();
    barChart('chartViews', group(perDay(V.cur, keys)), 'visninger', '#131D2E');
    barChart('chartClicks', group(perDay(C.cur, keys)), 'klik', '#B68B48');
    const tkMap = {};
    if (useVideos) vidCur.forEach(v => { const k = dayKey(v.udgivet); tkMap[k] = (tkMap[k] || 0) + (v.visninger || 0); });
    else tkCur.forEach(d => tkMap[d.dato] = d.visninger || 0);
    barChart('chartTiktok', group(keys.map(k => ({ key:k, value:tkMap[k] || 0 }))), 'visninger', '#131D2E');

    const gMap = Object.fromEntries(gCur.map(d => [d.dato, d.visninger || 0]));
    barChart('chartGoogle', group(keys.map(k => ({ key:k, value:gMap[k] || 0 }))), 'visninger', '#B68B48');

    // Bilplejer-tabel
    const vc = {}, cc = {};
    V.cur.forEach(r => vc[r.butik] = (vc[r.butik] || 0) + 1);
    C.cur.forEach(r => cc[r.butik] = (cc[r.butik] || 0) + 1);
    const rows = active.map(s => ({ name:s.name, city:s.city, v:vc[s.name] || 0, c:cc[s.name] || 0 }))
      .sort((a, b) => b.c - a.c || b.v - a.v || a.name.localeCompare(b.name, 'da'));
    document.getElementById('shopTable').innerHTML = rows.length ? rows.map(r =>
      `<tr><td>${esc(r.name)}</td><td class="hide-sm">${esc(r.city)}</td><td class="st-num">${fmt(r.v)}</td><td class="st-num">${fmt(r.c)}</td><td class="st-num">${r.v ? Math.round(r.c / r.v * 100) + '%' : '–'}</td></tr>`
    ).join('') : '<tr><td colspan="5" class="st-empty">Ingen aktive bilplejere.</td></tr>';

    // Kontaktmetoder
    const mc = {};
    C.cur.forEach(r => { const k = METHOD_NAMES[(r.metode || '').toLowerCase()] || (r.metode ? r.metode : 'Ukendt (før i dag)'); mc[k] = (mc[k] || 0) + 1; });
    hBars('methodBars', mc, 'Ingen kontaktklik i perioden endnu.');

    // Byer
    const bc = {};
    S.cur.forEach(r => { if (!r.by) return; const k = r.by.trim().charAt(0).toUpperCase() + r.by.trim().slice(1).toLowerCase(); bc[k] = (bc[k] || 0) + 1; });
    hBars('cityBars', bc, 'Ingen søgninger endnu. De bliver talt fra i dag.', 8);

    // Populære byer-knapperne på forsiden
    const bk = { 'København':0, 'Aarhus':0, 'Odense':0 };
    B.cur.forEach(r => { if (r.by) bk[r.by] = (bk[r.by] || 0) + 1; });
    if (B.cur.length) hBars('byknapBars', bk, '');
    else document.getElementById('byknapBars').innerHTML = '<div class="st-empty">Ingen klik endnu. De bliver talt fra i dag.</div>';

    // Kilder (hvor kom den besøgende fra)
    const kc = {}, kv = {};
    C.cur.forEach(r => { const k = r.kilde || 'Ukendt (før 15/11)'; kc[k] = (kc[k] || 0) + 1; });
    V.cur.forEach(r => { const k = r.kilde || 'Ukendt (før 15/11)'; kv[k] = (kv[k] || 0) + 1; });
    hBars('kildeBars', kc, 'Ingen kontaktklik i perioden endnu.', 8);
    hBars('kildeViewBars', kv, 'Ingen profilvisninger i perioden endnu.', 8);

    // Værksted-partnerpilot: besøg på /partner/<navn>/ (fra 16/12)
    db.from('partner_besog').select('partner, qr, created_at').gte('created_at', startCur.toISOString()).lt('created_at', curEnd.toISOString()).then(({ data }) => {
      const pc = {};
      (data || []).forEach(r => { const k = r.partner + (r.qr ? ' (via QR)' : ' (andet)'); pc[k] = (pc[k] || 0) + 1; });
      hBars('partnerBars', pc, 'Ingen besøg på partnersider i perioden endnu.', 12);
    });

    // Leasing-siden (findbilplejere.dk/leasing)
    const lsNb = await db.from('nyhedsbrev').select('interesser, tilmeldt_at, kilde').eq('kilde', 'leasing');
    const lsTilm = (lsNb.data || []).filter(r => (r.interesser || []).includes('leasing'));
    const lsTilmCur = lsTilm.filter(r => inCur(r.tilmeldt_at)).length;
    const lsTilmPrev = lsTilm.filter(r => new Date(r.tilmeldt_at) < startCur && new Date(r.tilmeldt_at) >= startPrev).length;
    const lpC = C.cur.filter(r => r.kilde === 'Leasing-partner').length, lpCp = C.prev.filter(r => r.kilde === 'Leasing-partner').length;
    const lpV = V.cur.filter(r => r.kilde === 'Leasing-partner').length, lpVp = V.prev.filter(r => r.kilde === 'Leasing-partner').length;
    const lsTiles = document.getElementById('leasingTiles');
    if (lsTiles) {
      const ny = 'Tælles fra 28/11';
      lsTiles.innerHTML = [
        { lbl:'Besøg på siden', val:LB.cur.length, sub:delta(LB.cur.length, LB.prev.length, COUNT_START.leasing) || ny, accent:true },
        { lbl:'Besøg via udlejere', val:LB.cur.filter(r => r.by === 'Leasing-partner').length, sub:'Fra mails og udlejernes sider' },
        { lbl:'Søgninger på siden', val:LS.cur.length, sub:delta(LS.cur.length, LS.prev.length, COUNT_START.leasing) || ny },
        { lbl:'Tilmeldt to-do-listen', val:lsTilmCur, sub:delta(lsTilmCur, lsTilmPrev, COUNT_START.leasing) || ny },
        { lbl:'Profilvisninger herfra', val:lpV, sub:delta(lpV, lpVp, COUNT_START.leasing) || ny },
        { lbl:'Kontaktklik herfra', val:lpC, sub:delta(lpC, lpCp, COUNT_START.leasing) || ny },
      ].map(t => `<div class="st-tile${t.accent ? ' st-accent' : ''}"><div class="st-lbl">${t.lbl}</div><div class="st-val">${fmt(t.val)}</div><div class="st-sub">${t.sub || '&nbsp;'}</div></div>`).join('');
      const lk = {}; LB.cur.forEach(r => { const k = r.by || 'Ukendt'; lk[k] = (lk[k] || 0) + 1; });
      hBars('leasingKildeBars', lk, 'Ingen besøg i perioden endnu.', 8);
      const lb = {}; LS.cur.forEach(r => { if (!r.by) return; const k = r.by.charAt(0).toUpperCase() + r.by.slice(1); lb[k] = (lb[k] || 0) + 1; });
      hBars('leasingByBars', lb, 'Ingen søgninger i perioden endnu.', 8);
    }

    // Google-annoncer
    const ad = adDays.data || [];
    const adCur = ad.filter(d => d.dato >= dayKey(startCur) && d.dato <= lastKey), adPrev = ad.filter(d => d.dato < dayKey(startCur));
    const kr = n => (Math.round((n || 0) * 100) / 100).toLocaleString('da-DK', { minimumFractionDigits:0, maximumFractionDigits:2 }) + ' kr.';
    const adKlik = sum(adCur, 'klik'), adKr = sum(adCur, 'forbrug'), adVis = sum(adCur, 'visninger');
    const adKontakt = C.cur.filter(r => r.kilde === 'Google-annonce').length;
    const adKontaktPrev = C.prev.filter(r => r.kilde === 'Google-annonce').length;
    const waiting = 'Venter på første tal';
    document.getElementById('adsTiles').innerHTML = [
      { lbl:'Annonceklik', val:adKlik, sub:ad.length ? delta(adKlik, sum(adPrev, 'klik'), COUNT_START.ads) : waiting },
      { lbl:'Vist på Google', val:adVis, sub:ad.length ? (adVis ? `${Math.round(adKlik / adVis * 1000) / 10}% klikkede` : '&nbsp;') : waiting },
      { lbl:'Brugt', val:kr(adKr), sub:ad.length ? delta(Math.round(adKr), Math.round(sum(adPrev, 'forbrug')), COUNT_START.ads) : waiting },
      { lbl:'Pris pr. klik', val:adKlik ? kr(adKr / adKlik) : '–', sub:'Gennemsnit i perioden' },
      { lbl:'Kontaktklik fra annoncer', val:adKontakt, sub:adKontakt || adKontaktPrev ? delta(adKontakt, adKontaktPrev, COUNT_START.ads) : 'Tælles fra 15/11', accent:true },
      { lbl:'Pris pr. kontaktklik', val:adKontakt ? kr(adKr / adKontakt) : '–', sub:'Brugt ÷ kontaktklik fra annoncer', accent:true }
    ].map(t => `<div class="st-tile${t.accent ? ' st-accent' : ''}"><div class="st-lbl">${t.lbl}</div><div class="st-val">${typeof t.val === 'number' ? fmt(t.val) : t.val}</div><div class="st-sub">${t.sub || '&nbsp;'}</div></div>`).join('');
    const adK = Object.fromEntries(adCur.map(d => [d.dato, d.klik || 0]));
    const adF = Object.fromEntries(adCur.map(d => [d.dato, Math.round(d.forbrug || 0)]));
    barChart('chartAdsKlik', group(keys.map(k => ({ key:k, value:adK[k] || 0 }))), 'klik', '#131D2E');
    barChart('chartAdsKr', group(keys.map(k => ({ key:k, value:adF[k] || 0 }))), 'kr.', '#B68B48');
    const adLast = ad.length ? ad.reduce((m, d) => d.opdateret > m ? d.opdateret : m, ad[0].opdateret) : null;
    document.getElementById('adsHint').textContent = adLast
      ? `Hentes automatisk fra Google Ads hver morgen · sidst ${new Date(adLast).toLocaleString('da-DK', { dateStyle:'short', timeStyle:'short' })}`
      : 'Hentes automatisk fra Google Ads hver morgen. Første tal kommer, når annoncerne er blevet vist.';
    // Kun søgninger fra seneste opdatering (gamle rækker bliver liggende i tabellen)
    const aw = adWords.data || [];
    const awLast = aw.reduce((m, w) => w.opdateret > m ? w.opdateret : m, '');
    const awFresh = aw.filter(w => new Date(awLast) - new Date(w.opdateret) < 6 * 3600e3).slice(0, 20);
    document.getElementById('adsTable').innerHTML = awFresh.length ? awFresh.map(w =>
      `<tr><td>${esc(w.soegeord)}</td><td class="st-num">${fmt(w.visninger)}</td><td class="st-num">${fmt(w.klik)}</td><td class="st-num">${kr(w.forbrug).replace(' kr.', '')}</td></tr>`
    ).join('') : '<tr><td colspan="4" class="st-empty">Ingen søgninger hentet endnu.</td></tr>';

    // TikTok
    const lastUpd = tk.length ? tk.reduce((m, d) => d.opdateret > m ? d.opdateret : m, tk[0].opdateret) : null;
    document.getElementById('tiktokHint').textContent = lastUpd
      ? `${useVideos ? 'Alle visninger på hver video, vist på den dag videoen blev lagt op. ' : ''}Hentes automatisk fra Metricool hver morgen · sidst ${new Date(lastUpd).toLocaleString('da-DK', { dateStyle:'short', timeStyle:'short' })}`
      : 'Hentes automatisk fra Metricool hver morgen. Første tal kommer, når videoerne har fået visninger.';
    // Google
    const gLast = g.length ? g.reduce((m, d) => d.opdateret > m ? d.opdateret : m, g[0].opdateret) : null;
    document.getElementById('googleHint').textContent = gLast
      ? `Hentes automatisk fra Google Search Console hver morgen (Google er 2-3 dage bagud) · sidst ${new Date(gLast).toLocaleString('da-DK', { dateStyle:'short', timeStyle:'short' })}`
      : 'Hentes automatisk fra Google Search Console hver morgen.';
    const words = gWords.data || [];
    document.getElementById('googleTable').innerHTML = words.length ? words.map(w =>
      `<tr><td>${esc(w.soegeord)}</td><td class="st-num">${fmt(w.visninger)}</td><td class="st-num">${w.position != null ? Math.round(w.position) : '–'}</td></tr>`
    ).join('') : '<tr><td colspan="3" class="st-empty">Ingen søgeord hentet endnu.</td></tr>';

    const vids = uniqVideos(tkVideos.data).slice(0, 12);
    document.getElementById('videoTable').innerHTML = vids.length ? vids.map(v =>
      `<tr><td><a href="${esc(v.url)}" target="_blank" rel="noopener">${esc((v.beskrivelse || 'Video').slice(0, 60))}</a></td><td class="hide-sm">${v.udgivet ? new Date(v.udgivet).toLocaleDateString('da-DK') : '–'}</td><td class="st-num">${fmt(v.visninger)}</td><td class="st-num">${fmt(v.likes)}</td><td class="st-num hide-sm">${fmt(v.kommentarer)}</td><td class="st-num hide-sm">${fmt(v.delinger)}</td></tr>`
    ).join('') : '<tr><td colspan="6" class="st-empty">Ingen videoer hentet endnu.</td></tr>';

    document.getElementById('stUpdated').textContent = `Opdateret ${new Date().toLocaleString('da-DK', { dateStyle:'short', timeStyle:'short' })} · viser ${periodText()}`;
    document.querySelectorAll('#tab-stat h3').forEach(h => h.textContent = h.textContent.replace(/pr\. (dag|uge|måned)/, 'pr. ' + { dag:'dag', uge:'uge', maaned:'måned' }[gran]));
  } catch (e) {
    console.error(e);
    document.getElementById('stUpdated').textContent = 'Kunne ikke hente tallene. Prøv at trykke Opdater.';
  }
}

// ---------- Grafer ----------
function barChart(id, data, unit, color){
  const el = document.getElementById(id);
  chartState[id] = [data, unit, color];
  const W = Math.max(280, el.clientWidth || 520), H = 180, padL = 30, padB = 22, padT = 8;
  const max = Math.max(1, ...data.map(d => d.value));
  const step = niceStep(max);
  const top = Math.ceil(max / step) * step;
  const iw = W - padL, ih = H - padB - padT;
  const bw = iw / data.length, gap = Math.min(2, bw * 0.25);
  const y = v => padT + ih - v / top * ih;
  let s = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${unit} pr. ${{ dag:'dag', uge:'uge', maaned:'måned' }[gran]}">`;
  for (let v = 0; v <= top; v += step) {
    s += `<line x1="${padL}" x2="${W}" y1="${y(v)}" y2="${y(v)}" stroke="${v ? '#EEEDE9' : '#C9C8C2'}" stroke-width="1"/>`;
    s += `<text x="${padL - 6}" y="${y(v) + 4}" font-size="10" fill="#6B7280" text-anchor="end">${fmt(v)}</text>`;
  }
  const every = Math.ceil(data.length / Math.max(3, Math.floor(W / 80)));
  data.forEach((d, i) => {
    const x = padL + i * bw + gap / 2, w = Math.max(1, bw - gap), h = ih - (y(d.value) - padT);
    if (d.value > 0) {
      const r = Math.min(4, w / 2, h);
      s += `<path d="M${x},${y(0)} V${y(d.value) + r} Q${x},${y(d.value)} ${x + r},${y(d.value)} H${x + w - r} Q${x + w},${y(d.value)} ${x + w},${y(d.value) + r} V${y(0)} Z" fill="${color}"/>`;
    }
    if (i % every === 0 || i === data.length - 1 && data.length <= 8) s += `<text x="${x + w / 2}" y="${H - 6}" font-size="10" fill="#6B7280" text-anchor="middle">${d.label || shortDate(d.key)}</text>`;
    s += `<rect class="st-hit" data-i="${i}" x="${padL + i * bw}" y="${padT}" width="${bw}" height="${ih}" fill="transparent"/>`;
  });
  s += '</svg><div class="st-tip"></div>';
  el.innerHTML = s;
  const tip = el.querySelector('.st-tip'), svg = el.querySelector('svg');
  svg.querySelectorAll('.st-hit').forEach(r => {
    r.addEventListener('mouseenter', show); r.addEventListener('touchstart', show, { passive:true });
  });
  svg.addEventListener('mouseleave', () => tip.style.display = 'none');
  function show(e){
    const d = data[+e.target.dataset.i];
    const sc = svg.getBoundingClientRect().width / W;
    tip.innerHTML = `${d.label || shortDate(d.key)}: <b>${fmt(d.value)}</b> ${unit}`;
    tip.style.left = ((padL + (+e.target.dataset.i + 0.5) * bw) * sc) + 'px';
    tip.style.top = (y(d.value) * sc) + 'px';
    tip.style.display = 'block';
  }
}
const chartState = {};
let resizeT;
window.addEventListener('resize', () => { clearTimeout(resizeT); resizeT = setTimeout(() => Object.entries(chartState).forEach(([id, a]) => barChart(id, ...a)), 150); });
function niceStep(max){
  const raw = max / 4, p = Math.pow(10, Math.floor(Math.log10(raw)));
  const n = raw / p; return Math.max(1, (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * p);
}
function hBars(id, counts, emptyText, limit = 6){
  const entries = Object.entries(counts).sort((a, b) => b[1] - a[1]).slice(0, limit);
  const el = document.getElementById(id);
  if (!entries.length) { el.innerHTML = `<div class="st-empty">${emptyText}</div>`; return; }
  const max = entries[0][1];
  el.innerHTML = entries.map(([k, n]) => `<div class="st-barrow"><div>${esc(k)}</div><div class="st-track"><div class="st-fill" style="width:${n / max * 100}%"></div></div><div class="st-n">${fmt(n)}</div></div>`).join('');
}


// ---------- Faner + periode ----------
function setChip(b){ document.querySelectorAll('.st-chip[data-days]').forEach(x => x.classList.toggle('on', x === b)); }
document.querySelectorAll('.st-chip[data-days]').forEach(b => b.onclick = () => {
  setChip(b); pick = null; days = +b.dataset.days; tlAnchor = null; loadStatistik();
});
document.querySelectorAll('.st-segbtn').forEach(b => {
  b.classList.toggle('on', b.dataset.gran === gran);
  b.onclick = () => {
    gran = b.dataset.gran; localStorage.setItem('statGran', gran);
    document.querySelectorAll('.st-segbtn').forEach(x => x.classList.toggle('on', x === b));
    // Dage = alle dage i denne måned · Uger = denne uge · Måneder = hele denne måned som ét felt
    const now = new Date(), t0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    if (gran === 'uge') { const [y, w] = isoWeek(t0), s = weekMonday(y, w); pick = { start:s, end:addDays(s, 7) }; }
    else pick = { start:new Date(now.getFullYear(), now.getMonth(), 1), end:new Date(now.getFullYear(), now.getMonth() + 1, 1) };
    setChip(null); tlRef = null; tlAnchor = null; loadStatistik();
  };
});

// ---------- Tidslinjen (store felter + pile, som i Power BI) ----------
// Viser et udsnit: 10 dage, 5 uger eller 6 måneder. Pilene rykker 5 dage, 2 uger eller 3 måneder ad gangen.
const TL = { dag:{ show:10, step:5 }, uge:{ show:5, step:2 }, maaned:{ show:6, step:3 } };
const WD = ['søn','man','tir','ons','tor','fre','lør'];
let tlRef = null;    // starten af det sidste (højre) felt på tidslinjen
let tlAnchor = null; // første felt, når man trækker
function fmtD(d){ return `${d.getDate()}/${d.getMonth() + 1}`; }
function periodText(){
  const last = addDays(curEnd, -1);
  if (!pick) return `de sidste ${days} dage`;
  if (+curStart === +last) return `${curStart.getDate()}. ${MONTHS_LONG[curStart.getMonth()]} ${curStart.getFullYear()}`;
  return `${fmtD(curStart)}–${fmtD(last)} ${last.getFullYear()}`;
}
function unitStart(d){
  const x = new Date(d.getFullYear(), d.getMonth(), d.getDate());
  if (gran === 'uge') return addDays(x, -((x.getDay() || 7) - 1));
  if (gran === 'maaned') return new Date(x.getFullYear(), x.getMonth(), 1);
  return x;
}
function unitAdd(d, n){
  if (gran === 'uge') return addDays(d, 7 * n);
  if (gran === 'maaned') return new Date(d.getFullYear(), d.getMonth() + n, 1);
  return addDays(d, n);
}
function tlItems(){
  const items = [];
  for (let k = TL[gran].show - 1; k >= 0; k--) {
    const s = unitAdd(tlRef, -k), e = unitAdd(s, 1), l = addDays(e, -1);
    if (gran === 'dag') items.push({ start:s, end:e, big:String(s.getDate()), small:WD[s.getDay()].slice(0, 2), title:`${WD[s.getDay()]} ${s.getDate()}. ${MONTHS_LONG[s.getMonth()]} ${s.getFullYear()}` });
    else if (gran === 'uge') { const w = isoWeek(s)[1]; items.push({ start:s, end:e, top:'uge', big:String(w), small:fmtD(s), title:`Uge ${w} · ${fmtD(s)}–${fmtD(l)} ${l.getFullYear()}` }); }
    else items.push({ start:s, end:e, big:MONTHS[s.getMonth()], small:String(s.getFullYear()), title:`${MONTHS_LONG[s.getMonth()]} ${s.getFullYear()}` });
  }
  return items;
}
function renderTimeline(){
  const strip = document.getElementById('tlStrip'); if (!strip) return;
  const now = new Date(), today0 = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const maxRef = unitStart(today0);
  if (!tlRef) { const last = addDays(curEnd, -1); tlRef = unitStart(last > today0 ? today0 : last); }
  if (tlRef > maxRef) tlRef = maxRef;
  const items = tlItems();
  const f = items[0].start, l = addDays(items[items.length - 1].end, -1);
  document.getElementById('tlTitle').textContent = gran === 'maaned' ? `${MONTHS[f.getMonth()]} ${f.getFullYear()} – ${MONTHS[l.getMonth()]} ${l.getFullYear()}` : `${fmtD(f)} – ${fmtD(l)} ${l.getFullYear()}`;
  document.getElementById('tlNext').disabled = +tlRef >= +maxRef;
  document.getElementById('tlSel').textContent = 'Valgt: ' + periodText();
  strip.innerHTML = items.map((it, i) => {
    const on = curStart && it.start < curEnd && it.end > curStart;
    const isToday = it.start <= today0 && it.end > today0;
    return `<div class="tl-box${on ? ' on' : ''}${isToday ? ' today' : ''}" data-i="${i}" title="${it.title}">${it.top ? `<small>${it.top}</small>` : ''}<b>${it.big}</b><small>${it.small}</small></div>`;
  }).join('');
  strip._items = items;
}
(function initTimeline(){
  const strip = document.getElementById('tlStrip'); if (!strip) return;
  const nav = dir => { tlRef = unitAdd(tlRef, dir * TL[gran].step); renderTimeline(); };
  document.getElementById('tlPrev').onclick = () => nav(-1);
  document.getElementById('tlNext').onclick = () => nav(1);
  let dragging = false, a = null, b = null;
  const boxAt = e => { const el = document.elementFromPoint(e.clientX, e.clientY); const bx = el && el.closest('.tl-box'); return bx && strip.contains(bx) && !bx.classList.contains('fut') ? +bx.dataset.i : null; };
  const paint = () => strip.querySelectorAll('.tl-box').forEach(x => { const i = +x.dataset.i; x.classList.toggle('on', i >= Math.min(a, b) && i <= Math.max(a, b)); });
  strip.addEventListener('pointerdown', e => {
    const i = boxAt(e); if (i == null) return;
    e.preventDefault();
    a = e.shiftKey && tlAnchor && tlAnchor.items === strip._items ? tlAnchor.i : i; b = i; dragging = true; paint();
  });
  strip.addEventListener('pointermove', e => { if (!dragging) return; const i = boxAt(e); if (i != null && i !== b) { b = i; paint(); } });
  const finish = () => {
    if (!dragging) return; dragging = false;
    const items = strip._items, lo = Math.min(a, b), hi = Math.max(a, b);
    tlAnchor = { items, i:a };
    pick = { start:items[lo].start, end:items[hi].end };
    setChip(null); loadStatistik();
  };
  window.addEventListener('pointerup', finish);
  window.addEventListener('pointercancel', () => { dragging = false; renderTimeline(); });
  window.addEventListener('resize', () => { if (isStatTab()) renderTimeline(); });
})();
function isStatTab(){ return document.getElementById('tab-stat').style.display !== 'none'; }
function showTab(name){
  document.getElementById('tab-admin').style.display = name === 'stat' ? 'none' : 'block';
  document.getElementById('tab-stat').style.display = name === 'stat' ? 'block' : 'none';
  document.querySelectorAll('.admin-tab').forEach(t => t.classList.toggle('on', t.dataset.tab === name));
  localStorage.setItem('adminTab', name);
  if (name === 'stat') { statLoaded = true; loadStatistik(); loadMailliste(); }
}
document.addEventListener('visibilitychange', () => { if (!document.hidden && statLoaded && isStatTab()) loadStatistik(); });

// ---- Mailliste (nyhedsbrev til bilejere) ----
let nbRows = [];
const NB_NAVN = { saesontips: 'Sæsontips', tilbud: 'Tilbud', leasing: 'To-do-liste (leasing)' };
async function loadMailliste(){
  const { data, error } = await db.from('nyhedsbrev').select('email, postnummer, interesser, tilmeldt_at, afmeldt_at, afmeld_token').order('tilmeldt_at', { ascending:false });
  const h = document.getElementById('nbOverblik'); if (!h) return;
  if (error){ h.textContent = 'Kunne ikke hente maillisten'; return; }
  nbRows = data || [];
  const aktive = nbRows.filter(r => !r.afmeldt_at);
  const n = k => aktive.filter(r => (r.interesser || []).includes(k)).length;
  h.textContent = `${aktive.length} aktive · ${n('saesontips')} vil have sæsontips · ${n('tilbud')} vil have tilbud · ${n('leasing')} har bedt om to-do-listen · ${nbRows.length - aktive.length} afmeldt`;
  const esc = t => String(t ?? '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]);
  document.getElementById('nbTable').innerHTML = aktive.slice(0, 50).map(r => `<tr><td>${esc(r.email)}</td><td class="hide-sm">${esc(r.postnummer || '')}</td><td>${(r.interesser || []).map(i => NB_NAVN[i] || i).join(', ')}</td><td class="st-num hide-sm">${new Date(r.tilmeldt_at).toLocaleDateString('da-DK')}</td></tr>`).join('') || '<tr><td colspan="4" style="color:#6B7280;">Ingen tilmeldte endnu</td></tr>';
}
function downloadMailliste(){
  const aktive = nbRows.filter(r => !r.afmeldt_at);
  const q = v => '"' + String(v ?? '').replace(/"/g, '""') + '"';
  const lines = ['EMAIL;POSTNUMMER;SAESONTIPS;TILBUD;TILMELDT;AFMELD_LINK'].concat(aktive.map(r => [
    q(r.email), q(r.postnummer || ''), (r.interesser || []).includes('saesontips') ? 'ja' : 'nej', (r.interesser || []).includes('tilbud') ? 'ja' : 'nej',
    q(r.tilmeldt_at), q('https://findbilplejere.dk/afmeld.html?t=' + r.afmeld_token)
  ].join(';')));
  const blob = new Blob(['﻿' + lines.join('\n')], { type: 'text/csv;charset=utf-8' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'mailliste-findbilplejere.csv'; a.click();
}
