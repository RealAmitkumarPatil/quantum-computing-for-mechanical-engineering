# Hosting the Course Site for Free

The course site in [`web/`](web/index.html) is a **100% static bundle**: no backend, no accounts, no third-party CDNs or external script includes, and no ads, payments, or analytics trackers. Any static host can serve it.

All internal links are relative (`audio/...`, `media/...`, `assets/...`, `./course_index.json`), so the site works from a sub-path such as `https://<username>.github.io/<repo-name>/` with no configuration changes.

---

## Option A: GitHub Pages (workflow included)

This repository ships [`.github/workflows/deploy-pages.yml`](.github/workflows/deploy-pages.yml) and [`web/.nojekyll`](web/.nojekyll).

1. Open **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
2. Open **Actions → Deploy Static Course to GitHub Pages → Run workflow**.
3. The site is published at `https://<username>.github.io/<repo-name>/`.

The workflow is manual by default. To redeploy on every push to `main`, add `push: { branches: ["main"] }` under `on:` in the workflow file.

## Option B: Cloudflare (free static hosting)

Cloudflare serves static sites on its Free plan with no payment method. The repository includes [`wrangler.jsonc`](wrangler.jsonc), which tells Cloudflare to serve the [`web/`](web/index.html) folder as static assets, so the default deploy command works unchanged. Static asset requests are free and unmetered, and [`web/_headers`](web/_headers) is applied automatically.

1. In the Cloudflare dashboard open **Workers & Pages → Create application → Connect to Git** and select this repository (grant access to this one repository only).
2. Keep the project name equal to the `name` in `wrangler.jsonc` (`quantum-computing-for-mechanical-engineering`).
3. Leave the **Build command** empty and keep the default **Deploy command** (`npx wrangler deploy`).
4. Click **Deploy**. Every later push to `main` redeploys automatically.

Leave Web Analytics off and skip custom domains (domains cost money). Alternatively, use **Direct Upload** and drag in the `web` folder; no build step is required.

## Previewing locally

```powershell
python -m http.server 8765 --bind 127.0.0.1 --directory web
# Open http://127.0.0.1:8765/index.html
```

The tutor page ([`web/tutor.html`](web/tutor.html)) loads [`web/course_index.json`](web/course_index.json) with `fetch`, so it needs an HTTP server; opening the HTML file directly from disk will not load the index.

## What the tutor does

[`web/tutor.html`](web/tutor.html) runs TF-IDF cosine retrieval entirely in the visitor's browser against the pre-built course index. It needs no API keys, makes no network calls at runtime, and politely refuses questions that fall outside the indexed course material (cosine score below 0.11).

## Size limits

No single file in `web/` exceeds 25 MB, which stays under Cloudflare Pages' per-file cap and GitHub's 100 MB per-file limit.
