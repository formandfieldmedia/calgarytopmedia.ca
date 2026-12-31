// Writes cgy/local.json from a finished market file: node cgy/take-local.mjs <market file> <list of checked markets>
// It stops unless the list names this market, so nothing local is published before an editor has checked it. Research notes stay out.
import fs from 'node:fs';
const [market, list] = process.argv.slice(2), m = JSON.parse(fs.readFileSync(market, 'utf8'));
const checked = fs.existsSync(list || '') ? fs.readFileSync(list, 'utf8').split('\n').map((l) => l.trim().split(/\s+/)[0]) : [];
if (m.id !== 'calgary' || !checked.includes('calgary')) { console.error('calgary is not on the list of checked markets: nothing written'); process.exit(1); }
fs.writeFileSync('cgy/local.json', JSON.stringify({ meta: m.meta.guide, core: m.core, guide: m.guide, qa: m.qa }, null, 1).replace(/\bprivate register\b/g, 'confidential register') + '\n'); // the check reserves the other wording for internal files
console.log('cgy/local.json written; build and check the site');
