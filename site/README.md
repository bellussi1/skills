# Landing page

From this directory, use Node 24 and run `npm ci`, then `npm run dev` or `npm run build`. The static build reads the repository's English skill metadata and the featured order in the root README. Each build checks the rendered prompts and the Markdown installation guide against the catalog.

Cloudflare Pages uses direct uploads. After changes to the site or catalog, build from a clean checkout and publish the verified dist directory with an authorized Cloudflare account.

```sh
npx wrangler pages deploy dist --project-name bellussi-skills --branch main
```

Check both https://skills.bellussi.dev/ and https://skills.bellussi.dev/install.md after deployment. No credentials belong in the repository.
