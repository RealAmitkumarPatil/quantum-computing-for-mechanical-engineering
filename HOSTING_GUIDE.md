# Hosting the Course Site for Free

The course site in [`web/`](web/index.html) is a **100% static bundle**: no backend, no accounts, no third-party CDNs or external `<script src=...>` calls, and no ads, payments, or analytics trackers. Any static host can serve it.

All internal links are relative (`audio/...`, `media/...`, `assets/...`, `./course_index.json`), so the site works from a sub-path such as `https://<username>.github.io/<repo-name>/` with no configuration changes.

---

## Option A: GitHub Pages (workflow included)

This repository ships [`.github/workflows/deploy-pages.yml`](.github/workflows/deploy-pages.yml) and [`web/.nojekyll`](web/.nojekyll).

1. Open **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
2. Open **Actions → Deploy Static Course to GitHub Pages → Run workflow**.
3. The site is published at `https://<username>.github.io/<repo-name>/`.

The workflow is manual by default. To redeploy on every push to `main`, add `push: { branches: ["main"] }` under `on:` in the workflow file.

## Option B: Cloudflare Pages

Cloudflare Pages serves static sites on its Free plan (up to 20,000 files, 25 MB per file) and applies the headers in [`web/_headers`](web/_headers).

1. In the Cloudflare dashboard open **Workers & Pages → Create application → Pages → Connect to Git** and select this repository.
2. Set **Production branch** to `main`, **Framework preset** to `None`, leave the **Build command** empty, and set **Build output directory** to `web`.
3. Click **Save and Deploy**.

Alternatively use Direct Upload (or `wrangler pages deploy web`); no build step is required.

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
