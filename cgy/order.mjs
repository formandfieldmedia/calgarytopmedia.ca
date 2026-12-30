// Rules this website keeps, checked while it is built: the order of the industries, the photographs a subject may show,
// the names in the enquiry forms, French wording and typography, and the weight of the image files. The build stops when a
// page breaks one of them.

// The order of the industries. `key` is stable; every industry page belongs to one key, and its number is its place here.
export const HIERARCHY = [
  ['advertising', 'Advertising & Commercials', 'Publicité et messages publicitaires'],
  ['video', 'Cinematic Video Production', 'Production vidéo cinématographique'],
  ['oilfield', 'Oilfield Services', 'Services pétroliers'],
  ['oilgas', 'Oil & Gas', 'Pétrole et gaz'],
  ['energy', 'Energy & Utilities', 'Énergie et services publics'],
  ['construction', 'Construction & Infrastructure', 'Construction et infrastructures'],
  ['engineering', 'Engineering', 'Ingénierie'],
  ['datacentres', 'Data Centres, AI & Digital Infrastructure', 'Centres de données, IA et infrastructures numériques'],
  ['industrial', 'Industrial & Manufacturing', 'Industrie et fabrication'],
  ['mining', 'Mining & Natural Resources', 'Mines et ressources naturelles'],
  ['corporate', 'Corporate & Enterprise', 'Entreprises et grandes organisations'],
  ['financial', 'Banking, Finance & Investment', 'Banques, finance et investissement'],
  ['defence', 'Military, Defence & Aerospace', 'Militaire, défense et aérospatiale'],
  ['architecture', 'Architecture & Commercial Real Estate', 'Architecture et immobilier commercial'],
  ['technology', 'Technology & Telecommunications', 'Technologie et télécommunications'],
  ['agriculture', 'Agriculture & Agribusiness', 'Agriculture et agroentreprise'],
  ['transportation', 'Transportation & Logistics', 'Transport et logistique'],
  ['forestry', 'Forestry & Wood Products', 'Foresterie et produits du bois'],
  ['government', 'Government & Public Sector', 'Gouvernement et secteur public'],
  ['healthcare', 'Healthcare & Pharmaceuticals', 'Santé et pharmaceutique'],
  ['education', 'Education & Research', 'Éducation et recherche'],
  ['consumer', 'Consumer Products & Retail', 'Produits de consommation et commerce de détail'],
  ['automotive', 'Automotive', 'Automobile'],
  ['sports', 'Professional Sports', 'Sport professionnel'],
  ['entertainment', 'Entertainment & Hospitality', 'Divertissement et hôtellerie'],
  ['luxury', 'Luxury', 'Luxe'],
  ['fashion', 'Fashion', 'Mode'],
].map(([key, en, fr], i) => ({ n: i + 1, key, en, fr }));
export const RANK = Object.fromEntries(HIERARCHY.map((h) => [h.key, h.n]));

// Subjects that never open a list, and subjects that stay out of the advertising channels on the homepage.
const NEVER_LEAD = ['sports', 'automotive', 'entertainment', 'luxury', 'fashion'], NOT_IN_CHANNELS = ['sports', 'automotive', 'luxury', 'fashion'], LAST = 'fashion';

// The photographs a page may draw from, by subject and in order of preference. When a subject has none left, the page shows
// a typographic panel instead of an unrelated picture. Calgary views appear on place pages and place features only.
export const PHOTO_SUBJECTS = {
  production: ['production'], product: ['product'], engineering: ['engineering', 'infrastructure'],
  construction: ['construction', 'infrastructure'], infrastructure: ['infrastructure', 'construction', 'engineering'],
  corporate: ['corporate', 'finance'], finance: ['finance', 'corporate'], industrial: ['industrial'],
  defence: ['defence', 'aviation'], aviation: ['aviation', 'defence'], energy: ['energy', 'mining'], mining: ['mining', 'energy'],
  port: ['port'], tech: ['tech'], healthcare: ['healthcare'], telecom: ['telecom', 'tech'], agriculture: ['agriculture'],
  forestry: ['forestry'], events: ['events', 'production'],
  oilfield: ['oilfield', 'oilgas', 'industrial', 'energy'], oilgas: ['oilgas', 'oilfield', 'industrial', 'energy'], datacentre: ['datacentre', 'tech'], renewables: ['renewables', 'energy'],
  realestate: ['architecture', 'construction'], architecture: ['architecture', 'construction'], transport: ['transport', 'aviation'], environment: ['environment', 'energy'],
  government: ['government', 'architecture'], hospitality: ['hospitality', 'events'], retail: ['retail', 'product'], education: ['education', 'architecture'], sport: ['sport'], automotive: ['automotive'], luxury: ['luxury'], fashion: ['fashion'],
};
const ADVERTISING_SUBJECTS = ['production', 'product'];

// Stops the build when a list of industries, in the order a page shows them, leaves the order above.
export function assertOrder(keys, where) {
  const bad = keys.filter((k) => !RANK[k]); if (bad.length) throw new Error(`${where}: unknown key ${bad.join(', ')}`);
  for (let i = 1; i < keys.length; i++) if (RANK[keys[i]] < RANK[keys[i - 1]]) throw new Error(`${where}: ${keys[i]} is listed after ${keys[i - 1]}, out of order`);
  if (keys.length && NEVER_LEAD.includes(keys[0])) throw new Error(`${where}: ${keys[0]} may not lead`);
  if (keys.includes(LAST) && keys.at(-1) !== LAST) throw new Error(`${where}: ${LAST} must be last`);
}
export function assertShowcase(keys, where) {
  const bad = keys.filter((k) => NOT_IN_CHANNELS.includes(k)); if (bad.length) throw new Error(`${where}: ${bad.join(', ')} may not appear here`);
  assertOrder(keys, where);
}
// An advertising headline shows production or product photography only.
export function assertAdvertisingImage(subject, where) {
  if (!ADVERTISING_SUBJECTS.includes(subject)) throw new Error(`${where}: an advertising headline shows production or product photography, not ${subject}`);
}

// One number per industry, the same on every page and in both languages: its place in the order, padded to two digits
// ("07"). Where one key has several pages, each adds its position ("07.1", "07.2").
export function industryNumber(key, k = 1, count = 1) {
  if (!RANK[key]) throw new Error(`industry number: unknown key ${key}`);
  const n = String(RANK[key]).padStart(2, '0'); return count > 1 ? `${n}.${k}` : n;
}

// Industries that must keep a page of their own, with the key each one belongs to.
const REQUIRED = [[['oilfield-services'], 'oilfield'], [['oil-and-gas'], 'oilgas'], [['energy-utilities'], 'energy'], [['construction'], 'construction'],
    [['engineering-epcm'], 'engineering'], [['architecture'], 'architecture'], [['data-centres-ai'], 'datacentres'], [['industrial-manufacturing'], 'industrial'],
    [['mining-natural-resources'], 'mining'], [['forestry-wood-products'], 'forestry'], [['military-defence-aerospace'], 'defence'], [['fashion'], 'fashion']];
export function assertSectors(pages, where) {
  const m = new Map(pages); for (const [slugs, k] of REQUIRED) if (!slugs.some((s) => m.get(s) === k)) throw new Error(`${where}: page ${slugs.join(' or ')} (${k}) is missing or misfiled`);
}

// Enquiry forms: every project type appears once. Types that differ only by joining words, word order or a contract word
// (program, retainer, agreement…) count as the same type.
const STOP = new Set(['a', 'an', 'the', 'or', 'and', 'of', 'for', 'to', 'on', 'ou', 'et', 'de', 'du', 'des', 'la', 'le', 'les', 'un', 'une', 'pour', 'sur', 'd', 'l', 'à', 'au', 'aux']);
const CONTRACT = new Set(['program', 'programs', 'programme', 'retainer', 'agreement', 'contract', 'ongoing', 'continuous', 'monthly', 'annual', 'long', 'term', 'mandat', 'entente', 'contrat', 'continu', 'continue', 'mensuel', 'mensuelle', 'annuel', 'long', 'terme']);
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, ' ').split(/[^a-z0-9]+/).filter((w) => w && !STOP.has(w));
export function assertFormCategories(groups, where) {
  const seen = new Map(), names = new Set();
  for (const [name, types] of groups) {
    const nk = norm(name).sort().join(' '); if (names.has(nk)) throw new Error(`${where}: pathway "${name}" is listed twice`); names.add(nk);
    for (const ty of types) {
      const w = norm(ty).filter((x) => !CONTRACT.has(x)).sort().join(' '); if (!w) continue;
      if (seen.has(w)) throw new Error(`${where}: "${ty}" (${name}) duplicates ${seen.get(w)}`); seen.set(w, `"${ty}" (${name})`);
    }
  }
}

// Canadian French. These anglicisms and calques never appear in French copy; the build stops when one does.
export const FR_AVOID = [
  [/\bperform(e|é|ent|er|ant)\b/i, 'donner des résultats, efficace'], [/\bcorporati(f|fs|ve|ves)\b/i, 'd’entreprise, général'],
  [/\b(contenus?|campagnes?|versions?|vidéos?|publicités?|extraits?|formats?) socia(l|le|les|ux)\b/i, 'pour les médias sociaux'],
  [/\bmarketing social\b/i, 'marketing sur les médias sociaux'], [/\bmarketeurs?\b/i, 'spécialistes du marketing'],
  [/\bopportunités?\b/i, 'occasion, possibilité'], [/\bbumpers?\b/i, 'message de six secondes'], [/\bbillboards?\b/i, 'mention de commandite, panneau'],
  [/\bmasters?\b/i, 'copie maîtresse'], [/\bfootage\b/i, 'images, séquences'], [/\bshooting\b/i, 'tournage, séance photo'],
  [/\be-?mails?\b/i, 'courriel'], [/\bfaire du sens\b/i, 'avoir du sens'], [/\bau niveau de\b/i, 'en matière de'],
  [/\bmettre l’emphase\b/i, 'mettre l’accent'], [/\bcéduler\b/i, 'planifier'], [/\bà date\b/i, 'jusqu’à maintenant'],
  [/\brévision (de conformité|réglementaire)\b/i, 'examen de conformité, examen réglementaire'], [/\bsites? web\b/, 'site Web'],
  [/\bpost-production\b/i, 'postproduction'], [/\bpré-production\b/i, 'préproduction'], [/\bbranding\b/i, 'image de marque'],
];
export function assertFrench(text, where) {
  for (const [re, use] of FR_AVOID) { const m = text.match(re); if (m) throw new Error(`${where}: French copy contains "${m[0]}"; use ${use}`); }
}
// French typography: a non-breaking space before a colon and inside « », none before ; ? !
export function frenchTypography(text) {
  return text.replace(/(\S) :(?=\s|$)/g, '$1\u00a0:').replace(/« /g, '«\u00a0').replace(/ »/g, '\u00a0»');
}

// Image weight in bytes, by role: the usual size and the ceiling of the largest file served. Originals stay as they are.
export const IMAGE_BUDGET = { hero: [150e3, 350e3], standard: [80e3, 200e3], mobile: [50e3, 120e3], thumbnail: [20e3, 50e3] };
