// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { readdirSync, readFileSync } from 'node:fs';

// Retired products still build (old links land on a "no longer available" page) but are
// noindexed and kept out of the sitemap so search and AI engines don't surface them.
const productsDir = new URL('./src/content/products/', import.meta.url);
const retiredPaths = readdirSync(productsDir)
  .filter((f) => f.endsWith('.md') && /^retired:\s*true\s*$/m.test(readFileSync(new URL(f, productsDir), 'utf8')))
  .map((f) => `/shop/${f.replace(/\.md$/, '')}/`);

// Pages that stay out of the sitemap: the post-enquiry and payment screens, and the 404.
const sitemapExcluded = ['/thank-you/', '/payment/', '/404'];

// Sitemap lastmod comes from each product's and guide's dateModified, so it moves only when the
// content does.
const lastmodByPath = new Map();
for (const [dir, prefix] of [[productsDir, '/shop/'], [new URL('./src/content/guides/', import.meta.url), '/blogs/']]) {
  for (const f of readdirSync(dir)) {
    if (!f.endsWith('.md')) continue;
    const m = readFileSync(new URL(f, dir), 'utf8').match(/^dateModified:\s*['"]?(\d{4}-\d{2}-\d{2})/m);
    if (m) lastmodByPath.set(`${prefix}${f.replace(/\.md$/, '')}/`, m[1]);
  }
}

// https://astro.build/config
export default defineConfig({
  site: 'https://ecohappy.in',
  integrations: [sitemap({
    filter: (page) => !retiredPaths.some((p) => page.endsWith(p)) && !sitemapExcluded.some((p) => page.includes(p)),
    serialize: (item) => {
      const modified = lastmodByPath.get(new URL(item.url).pathname);
      return modified ? { ...item, lastmod: new Date(modified) } : item;
    },
  })],
  image: {
    // Astro's built-in Sharp-based image service; used via <Image>/<Picture> on product photos
  },
});
