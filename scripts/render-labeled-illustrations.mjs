#!/usr/bin/env node
// Overlay localized captions on text-free base illustrations.
// Usage: node scripts/render-labeled-illustrations.mjs [--src temp/labeled-src]
//          [--labels docs/planning/illustration-labels.json]
//          [--out public/illustrations] [--only name1,name2] [--locale en,ja] [--png] [--width 1600] [--small 560]
// Base image: <src>/<name>.png, artwork in the upper ~72%, empty navy bottom band.
// Output: <out>/<locale>/<name>.webp  (1600px wide)
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';

const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, a, i, arr) => {
    if (a.startsWith('--')) acc.push([a.slice(2), arr[i + 1] && !arr[i + 1].startsWith('--') ? arr[i + 1] : true]);
    return acc;
  }, []),
);
const SRC = args.src || 'temp/labeled-src';
const LABELS = args.labels || 'docs/planning/illustration-labels.json';
const OUT = args.out || 'public/illustrations';
const only = args.only ? String(args.only).split(',') : null;
const OUTW = Number(args.width || 1600);
const SMALL = args.small ? Number(args.small) : 0; // extra <name>-<small>.webp variant
const onlyLocale = args.locale ? String(args.locale).split(',') : null;

const W = 1600;
const FONT =
  "'Arial','Hiragino Sans','PingFang SC','PingFang TC','Apple SD Gothic Neo','Thonburi',sans-serif";
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// Rough advance width in em, per character class.
function textWidth(s, size) {
  let em = 0;
  for (const ch of s) {
    const c = ch.codePointAt(0);
    if ((c >= 0x2e80 && c <= 0x9fff) || (c >= 0xac00 && c <= 0xd7af) || (c >= 0xff00 && c <= 0xffef) || (c >= 0x3040 && c <= 0x30ff)) em += 1.0;
    else if (c >= 0x0e00 && c <= 0x0e7f) em += 0.55;
        else if (ch === ' ') em += 0.3;
    else em += 0.62;
  }
  return em * size;
}

// Greedy wrap into at most `maxLines` lines (null if impossible).
// Space-separated words stay whole; CJK / Thai text breaks per character.
const CJK = /[\u2e80-\u9fff\uac00-\ud7af\u3040-\u30ff\u0e00-\u0e7f]/;
function wrap(label, maxW, size, maxLines) {
  if (textWidth(label, size) <= maxW) return [label];
  const toks = [];
  label.split(' ').forEach((w) => {
    if (CJK.test(w)) [...w].forEach((ch, i) => toks.push({ t: ch, sp: i === 0 }));
    else w.split(/(?<=-)/).forEach((part, i) => toks.push({ t: part, sp: i === 0 }));
  });
  const lines = [[]];
  for (const tk of toks) {
    const cur = lines[lines.length - 1];
    if (cur.length && textWidth(str([...cur, tk]), size) > maxW) lines.push([tk]);
    else cur.push(tk);
  }
  if (lines.length > maxLines) return null;
  if (lines.length === 2) {
    // rebalance: move tokens from line 1 to line 2 while it reduces the longest line
    let [a, b] = lines;
    while (a.length > 1) {
      const na = a.slice(0, -1), nb = [a[a.length - 1], ...b];
      if (Math.max(textWidth(str(na), size), textWidth(str(nb), size)) < Math.max(textWidth(str(a), size), textWidth(str(b), size))) { a = na; b = nb; } else break;
    }
    return [str(a), str(b)];
  }
  return lines.map(str);
}
function str(toks) {
  return toks.map((t, i) => (i && t.sp ? ' ' : '') + t.t).join('');
}

// Largest font size (<= 40) where every label fits in <= 2 lines; below 26px allow 3 lines.
function fitSize(labels, W) {
  const maxW = W / labels.length - 16 - 28;
  const ok = (size, lines) =>
    labels.every((l) => {
      const w = wrap(l, maxW, size, lines);
      return w && Math.max(...w.map((x) => textWidth(x, size))) <= maxW;
    });
  let size = 40;
  for (; size > 18 && !ok(size, 2); size--);
  if (size >= 26) return { size, maxLines: 2 };
  let s3 = 40;
  for (; s3 > 18 && !ok(s3, 3); s3--);
  return s3 > size + 3 ? { size: s3, maxLines: 3 } : { size, maxLines: 2 };
}

function buildSvg(labels, W, H, { size, maxLines: ML }) {
  const n = labels.length;
  const colW = W / n;
  const maxW = colW - 16;
  const lineH = size * 1.25;
  const wrapped = labels.map((l) => wrap(l, maxW - 28, size, ML) || [l]);
  const pillH = Math.max(...wrapped.map((w) => w.length)) * lineH + 30;
  const cy = H * 0.86;
  let out = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">`;
  wrapped.forEach((lines, i) => {
    const cx = colW * (i + 0.5);
    const pw = Math.min(maxW, Math.max(...lines.map((x) => textWidth(x, size))) + 72);
    out += `<rect x="${cx - pw / 2}" y="${cy - pillH / 2}" width="${pw}" height="${pillH}" rx="${pillH / 2 > 30 ? 28 : pillH / 2}" fill="#f6ecd6" fill-opacity="0.96"/>`;
    const y0 = cy - ((lines.length - 1) * lineH) / 2;
    lines.forEach((line, j) => {
      out += `<text x="${cx}" y="${y0 + j * lineH}" font-family="${FONT}" font-size="${size}" font-weight="700" fill="#14234f" text-anchor="middle" dominant-baseline="central">${esc(line)}</text>`;
    });
  });
  return out + '</svg>';
}

const labelsAll = JSON.parse(fs.readFileSync(LABELS, 'utf8'));
let count = 0;
for (const [name, byLocale] of Object.entries(labelsAll)) {
  if (only && !only.includes(name)) continue;
  const srcFile = path.join(SRC, `${name}.png`);
  if (!fs.existsSync(srcFile)) { console.warn(`skip ${name}: no base image`); continue; }
  const base = await sharp(srcFile).resize({ width: W }).toBuffer();
  const { height: H } = await sharp(base).metadata();
  // One font size per image so every language looks the same.
  const fits = Object.values(byLocale).map((l) => fitSize(l, W));
  const size = { size: Math.min(...fits.map((f) => f.size)), maxLines: Math.max(...fits.map((f) => f.maxLines)) };
  if (args.verbose) console.log(`${name}: size ${size.size}, lines ${size.maxLines}`);
  for (const [locale, labels] of Object.entries(byLocale)) {
    if (onlyLocale && !onlyLocale.includes(locale)) continue;
    const svg = Buffer.from(buildSvg(labels, W, H, size));
    const dir = path.join(OUT, locale);
    fs.mkdirSync(dir, { recursive: true });
    const composed = await sharp(base).composite([{ input: svg }]).png().toBuffer();
    await sharp(composed).resize({ width: OUTW }).webp({ quality: 82 }).toFile(path.join(dir, `${name}.webp`));
    if (SMALL) await sharp(composed).resize({ width: SMALL }).webp({ quality: 80 }).toFile(path.join(dir, `${name}-${SMALL}.webp`));
    if (args.png) await sharp(base).composite([{ input: svg }]).png().toFile(path.join(dir, `${name}.png`));
    count++;
  }
}
console.log(`rendered ${count} image(s) -> ${OUT}/<locale>/`);
