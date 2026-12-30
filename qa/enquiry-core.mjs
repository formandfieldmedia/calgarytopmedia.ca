// The enquiry on the contact page and at the end of the five service pages: opens on the right service, checks its fields, writes the
// message and addresses it to the sales mailbox with the website, city, province, language and industry. Nothing is posted.
// usage: node qa/enquiry-core.mjs http://localhost:8240
import puppeteer from 'puppeteer-core';
const BASE = process.argv[2], MAIL = 'sales@calgarytopmedia.ca';
const S = [['video', '/services/video-production/', 'Video production', '/fr/services/production-video/', 'Production vidéo'], ['web', '/services/enterprise-web-development/', 'Web development', '/fr/services/developpement-web-entreprise/', 'Développement Web'],
  ['fullstack', '/services/full-stack-development/', 'Full-stack development', '/fr/services/developpement-web-full-stack/', 'Développement Web full stack'], ['photo', '/services/commercial-photography/', 'Photography', '/fr/services/photographie-commerciale/', 'Photographie'],
  ['print', '/services/commercial-print-production/', 'Printing services', '/fr/services/production-imprimes-commerciaux/', 'Services d’impression']];
const cases = [];
for (const [id, en, ne, fr, nf] of S) cases.push([en, ne], [fr, nf], [`/contact/?service=${id}#f`, ne], [`/fr/contact/?service=${id}#f`, nf]);
// The four industry pages with a film of their own send both the service and the industry.
for (const [key, en, fr] of [['oil-and-gas', '/industries/oil-and-gas/', '/fr/industries/petrole-gaz/'], ['engineering-epcm', '/industries/engineering-epcm/', '/fr/industries/ingenierie-iagc/'], ['financial-services', '/industries/financial-services/', '/fr/industries/services-financiers/'], ['commercial-real-estate', '/industries/commercial-real-estate/', '/fr/industries/immobilier-commercial/']]) cases.push([en, 'Video production', key], [fr, 'Production vidéo', key]);
const b = await puppeteer.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--no-proxy-server', '--disable-gpu'] }); let bad = 0;
for (const [u, name, key] of cases) {
  const ctx = await b.createBrowserContext(), p = await ctx.newPage(), fr = u.startsWith('/fr/'), fault = [], posts = [];
  await p.setViewport({ width: 390, height: 844, isMobile: true, hasTouch: true }); await p.emulateMediaFeatures([{ name: 'prefers-reduced-motion', value: 'reduce' }]);
  p.on('pageerror', (e) => fault.push('script error ' + e.message)); p.on('request', (r) => r.method() === 'POST' && posts.push(r.url()));
  await p.goto(BASE + u, { waitUntil: 'networkidle0' });
  if (key) await p.goto(BASE + await p.$eval(`main a[href*="industry=${key}"]`, (a) => a.getAttribute('href')), { waitUntil: 'networkidle0' });
  const F = 'form[data-enq]', t = (f) => p.$eval(F, f), work = await t((f) => f.elements.work.value);
  if (work !== name) fault.push(`opens on "${work}"`);
  const chosen = await t((f) => ({ key: f.elements.industry.selectedOptions[0].dataset.k, text: f.elements.industry.selectedOptions[0].text })), industry = key && chosen.text;
  if (key && chosen.key !== key) fault.push('industry not chosen: ' + chosen.text);
  // An empty message is refused with a sentence, and the field is announced as invalid.
  await p.click(F + ' [data-next]'); if (!(await t((f) => f.querySelector('#e-message').textContent && f.elements.message.getAttribute('aria-invalid') === 'true'))) fault.push('no message for an empty field');
  await p.type(F + ' [name=message]', 'Test message. Please ignore.'); await p.click(F + ' [data-next]');
  if (await t((f) => f.querySelector('[data-s2]').hidden)) fault.push('second step does not open');
  await p.type(F + ' [name=name]', 'Test Person'); await p.type(F + ' [name=email]', 'not an address'); await p.click(F + ' [type=submit]');
  if (!(await t((f) => f.querySelector('#e-email').textContent))) fault.push('wrong email accepted');
  await t((f) => { f.elements.email.value = 'test@example.com'; }); await p.click(F + ' [type=submit]');
  const r = await p.evaluate(() => ({ shown: !document.querySelector('[data-res]').hidden, href: document.querySelector('[data-mail]').href })), m = new URL(r.href), body = (m.searchParams.get('body') || '').replace(/\u00a0/g, ' '), subject = m.searchParams.get('subject') || '';
  if (!r.shown) fault.push('the finished message is not shown');
  if (m.pathname !== MAIL) fault.push('addressed to ' + m.pathname);
  if (!subject.includes('Calgary Top Media') || !subject.includes(name)) fault.push('subject: ' + subject);
  for (const w of [...(fr ? ['Site Web : calgarytopmedia.ca', 'Ville : Calgary', 'Province ou territoire : Alberta', 'Langue : Français'] : ['Website: calgarytopmedia.ca', 'City: Calgary', 'Province or territory: Alberta', 'Language: English']), name, 'Test message. Please ignore.', 'Test Person', 'test@example.com', ...(industry ? [industry] : [])]) if (!body.includes(w)) fault.push(`message without "${w}"`);
  if (posts.length) fault.push('posted to ' + posts);
  if (fault.length) bad++; console.log(fault.length ? 'FAULT' : 'ok   ', u, '|', subject, fault.length ? '| ' + fault.join('; ') : ''); await ctx.close();
}
// Addresses used by earlier versions of the site still lead to the right form.
for (const [from, to] of [['/contact/?path=energy&division=oilfield-energy-media', '/contact/energy/?division=oilfield-energy-media'], ['/fr/contact/?path=energy&division=oilfield-energy-media', '/fr/contact/energie/?division=oilfield-energy-media'], ['/contact/?path=advertising&division=video-production', '/contact/?service=video#f'], ['/fr/contact/?path=production&division=enterprise-web-development', '/fr/contact/?service=web#f']]) {
  const p = await b.newPage(); await p.goto(BASE + from, { waitUntil: 'networkidle0' }); await new Promise((r) => setTimeout(r, 400)); const at = p.url().replace(BASE, ''); if (at !== to) bad++; console.log(at === to ? 'ok   ' : 'FAULT', from, '→', at); await p.close();
}
await b.close(); console.log(`${cases.length} enquiries, ${bad} with faults`); process.exit(bad ? 1 : 0);
