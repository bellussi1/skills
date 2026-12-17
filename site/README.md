# Landing page

From this directory, use Node 24 and run `npm ci`, then `npm run dev` or `npm run build`. The static build reads the repository's English skill metadata and the featured order in the root README. Each build checks the rendered prompts and the Markdown installation guide against the catalog.

## Production

The [GitHub Actions workflow](../.github/workflows/validate.yml) checks the catalog and builds the website on pushes and pull requests. Only the latest revision on `main` is eligible for production. Both jobs must pass before a separate job sends the static artifact to the existing Cloudflare Pages project `bellussi-skills` via Direct Upload.

The GitHub environment `pages-production` allows only the `main` branch. Keep `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN` in its environment secrets. Cloudflare Pages Edit applies to the selected account. Review deployment workflow changes carefully. When rotating the token, replace the secret, run the workflow on main, confirm the production commit in Pages and revoke the old token.

To redeploy the current commit, choose **Actions → Validate skills → Run workflow** on `main`. To roll back a broken change, revert it through a new commit. Re-running an older commit skips publication.

## Manual fallback

If GitHub Actions is unavailable, build from a clean checkout of the current main revision and publish the verified dist directory with an authorized Cloudflare account.

```sh
npx wrangler pages deploy dist --project-name bellussi-skills --branch main
```

Check both https://skills.bellussi.dev/ and https://skills.bellussi.dev/install.md after deployment. No credentials belong in the repository.
