// Repository-only editorial check; requires the repository's existing dependencies.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../../..');
const { handbookSchema } = await import(path.join(root, 'src/utils/contentSchema.mjs'));
const require = createRequire(import.meta.url);
const pnpm = path.join(root, 'node_modules/.pnpm');
const yamlDir = fs.readdirSync(pnpm).find(name => name.startsWith('js-yaml@'));
if (!yamlDir) throw Error('Requires existing repository js-yaml dependency');
const yaml = require(path.join(pnpm, yamlDir, 'node_modules/js-yaml'));
for (const name of ['shared-instructions-maintenance', 'cost-and-usage-guardrails']) {
  const text = fs.readFileSync(path.join(root, `src/content/docs/guide/team-enterprise/${name}.md`), 'utf8');
  handbookSchema.parse(yaml.load(text.split('---')[1]));
  const images = [...text.matchAll(/!\[[^\]]+\]\(([^)]+)\)/g)];
  if (images.length !== 1 || text.indexOf(images[0][0]) > text.indexOf('\n## ')) throw Error('image placement');
  console.log(`PASS: schema and image placement: ${name}`);
}
const prompts = JSON.parse(fs.readFileSync(path.join(root, 'temp/img/c.json'), 'utf8'));
if (Object.keys(prompts).length !== 2) throw Error('prompt count');
for (const [key, prompt] of Object.entries(prompts)) {
  if (!key.startsWith('c-') || !/Conveys [^.]+\.$/.test(prompt)) throw Error('prompt structure');
}
console.log('PASS: two c-prefixed image prompts');
