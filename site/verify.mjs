import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { skills, bundles } from './src/catalog.js';

const html = readFileSync('dist/index.html','utf8');
const guide = readFileSync('dist/install.md','utf8');
const total = Number(readFileSync('../README.md','utf8').match(/\*\*(\d+) skills across/)[1]);
assert.equal(skills.length, total);
assert.equal(new Set(skills.map(s => s.name)).size, total);
assert.equal(html.match(/data-copy=/g).length, total + bundles.length + 1);
assert.equal(html.match(/data-copy-cli=/g).length, total);
assert.ok(guide.includes('## Starter bundles'), 'install.md missing bundles');
for (const bundle of bundles) {
  assert.ok(html.includes(bundle.skills.join(', ')), bundle.id);
  assert.ok(guide.includes('- ' + bundle.id + ' ('), bundle.id);
}
for (const {name,folder} of skills) {
  assert.ok(guide.includes('- ' + name + ' (' + folder + '): '), name);
  assert.ok(html.includes('Install the ' + name + ' skill from '), name);
}
console.log('Verified ' + total + ' skill prompts and guide entries.');
