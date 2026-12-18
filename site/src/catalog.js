import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { resolve } from 'node:path';

export const repo = 'https://github.com/bellussi1/skills';
export const guide = 'https://skills.bellussi.dev/install.md';
const root = resolve('..');
const read = path => readFileSync(resolve(root, path), 'utf8');
const featured = read('README.md').split('## Featured skills')[1].split('## Choose')[0];
const categories = readdirSync(root, {withFileTypes:true})
  .filter(entry => entry.isDirectory() && !entry.name.startsWith('.') && entry.name !== 'site');

const categoryLabels = {
  'design': 'Design',
  'ai-and-agents': 'AI & Agents',
  'development': 'Development',
  'content-and-video': 'Content',
  'seo-and-marketing': 'SEO',
  'career': 'Career',
  'productivity-and-knowledge': 'Productivity',
};

export const bundles = JSON.parse(read('bundles.json'));
export const categoryList = categories.map(({name}) => ({
  id: name,
  label: categoryLabels[name] || name,
}));

export const skills = categories.flatMap(({name:category}) =>
  readdirSync(resolve(root,category), {withFileTypes:true})
    .filter(entry => entry.isDirectory())
    .flatMap(({name}) => {
      const folder = category + '/' + name;
      if (!readdirSync(resolve(root,folder)).includes('SKILL.md')) return [];
      const header = read(folder + '/SKILL.md').split('\n---')[0];
      const description = JSON.parse(header.match(/^description: (.+)$/m)[1]);
      const tags = header.match(/tags: "([^"]+)"/)[1];
      const order = featured.indexOf('(' + folder + '/SKILL.md)');
      const hasLab = existsSync(resolve(root, folder, 'references/lab.md'));
      return [{name,category,folder,description,tags,hasLab,order:order < 0 ? Infinity : order}];
    })
).sort((a,b) => a.order - b.order || a.name.localeCompare(b.name));

export const prompt = 'Read ' + guide + ', inspect this repository, and recommend one starter bundle or up to three skills. Wait for my confirmation before installing, then verify the installation.';
export function install(name) {
  return 'Install the ' + name + ' skill from ' + repo + ' for this project only. Follow ' + guide + ' and verify the installation.';
}
export function cliInstall(name) {
  return 'npx skills add bellussi1/skills --skill ' + name;
}
export function installBundle(bundle) {
  return 'Install the ' + bundle.skills.join(', ') + ' skills from ' + repo + ' for this project only. Follow ' + guide + ' and verify each installation.';
}
