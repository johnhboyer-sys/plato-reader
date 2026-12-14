// Lemma, gloss and parse for every token in ap17.json, from the live reader's
// own analyses (the same data its word popup reads). The review page cannot
// fetch, so build.py embeds the result.
//
//   curl -s https://plato-data.johnhboyer.com/Apology/book-01.json -o book-01.json
//   curl -s https://plato-data.johnhboyer.com/Apology/analyses.json -o analyses.json
//   node morph.mjs book-01.json analyses.json     # writes morph.json
//   node morph.mjs crito.json crito-an.json cr43   # Crito cut: cr43.json -> morph-cr43.json
//   node morph.mjs euth.json euth-an.json eu10     # prep_dialog.py cuts: eu10, io530
//
// morph.json: {token id: [card, ...]}, one card per headword, as the reader's
// word popup groups them (shared/components/WordPopup.svelte), likely readings
// first: {h: headword, g: gloss, c: class line, p: [parses], u: less likely}.
// A token with no analysis is left out.
import { readFileSync, writeFileSync } from 'node:fs';
import { betaToGreek } from '../../../shared/lib/betacode.ts';
import { classLine, withoutIndeclform } from '../../../shared/lib/popup-class.ts';

const [bookPath, anPath, cutName] = process.argv.slice(2);
const book = JSON.parse(readFileSync(bookPath, 'utf8'));
const an = JSON.parse(readFileSync(anPath, 'utf8'));
const cut = JSON.parse(readFileSync(new URL(`./${cutName || 'ap17'}.json`, import.meta.url), 'utf8'));
const key = {};
for (const s of book.segments) for (const l of s.greek) l.tokens.forEach((t, i) => { key[`${s.column}${l.n}.${i}`] = [t.t, t.k]; });
const out = {}, missing = [];
for (const [id, form] of cut.greek) {
  const [t, k] = key[id] || [];
  if (t !== form) throw new Error(`${id}: cut has ${form}, book has ${t}`);
  const a = an[k];
  if (!a || !a.length) { missing.push(`${id} ${form}`); continue; }
  const cards = new Map();
  for (const x of a) {
    const h = betaToGreek(x.lemma).replace(/\d+$/, '');
    let c = cards.get(h);
    if (!c) { c = { h, g: x.gloss || '', pos: [], p: [], u: true, lemma: x.lemma }; cards.set(h, c); }
    if (!c.g && x.gloss) c.g = x.gloss;
    c.pos.push(...(x.pos || []));
    if (!x.unlikely) c.u = false;
    const row = withoutIndeclform(x.parse || '');
    if (row && !c.p.includes(row)) c.p.push(row);
  }
  const all = [...cards.values()].map(c => ({ h: c.h, g: c.g, c: classLine(c.pos, c.lemma), p: c.p, u: c.u }));
  const likely = all.filter(c => !c.u), less = all.filter(c => c.u);
  out[id] = likely.length && less.length ? [...likely, ...less] : all.map(c => ({ ...c, u: false }));
}
writeFileSync(new URL(cutName ? `./morph-${cutName}.json` : './morph.json', import.meta.url), JSON.stringify(out, null, 0).replace(/\],"/g, '],\n"'));
console.log(Object.keys(out).length, 'of', cut.greek.length, 'tokens have analyses; missing:', missing.join(', ') || 'none');
