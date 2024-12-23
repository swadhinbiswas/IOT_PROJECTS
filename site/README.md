# IoT Portfolio Website

A self-contained, world-class static site for the 16-project IoT portfolio. No build step is required — `site/` contains the HTML, CSS, JavaScript and a local copy of every asset referenced by the UI.

## Deploy to Cloudflare Pages

**Option A — Git integration (recommended)**

1. Push the repository to GitHub.
2. In Cloudflare dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
3. Select `swadhinbiswas/IOT_PROJECTS`.
4. Build settings:
   - **Framework preset:** None
   - **Build command:** *(leave empty)*
   - **Build output directory:** `site`
   - **Root directory (advanced):** `main` branch, path `site` if offered; otherwise set output directory to `site` and leave root at repository root.
5. Environment variables: none required.
6. Deploy. Cloudflare automatically uses `site/_headers`, `site/_redirects`, and `site/404.html`.

**Option B — Direct upload**

Drag and drop the `site/` folder into **Workers & Pages → Create → Pages → Upload assets**. Set the project name (e.g. `iot-portfolio`) and deploy.

After deployment, update the `canonical` URL in `index.html`, `robots.txt` and `sitemap.xml` to your real `*.pages.dev` or custom domain.

## Local preview

```bash
cd site
python3 -m http.server 8080
# open http://localhost:8080
```

`projects.json` is fetched over HTTP, so opening `index.html` directly as a `file://` URL will not load the catalog — use the local server above.

## What is inside

| File | Purpose |
|---|---|
| `index.html` | Single-page app shell: hero, catalog, architecture, videos, quick start, roadmap, about, modal. |
| `styles.css` | Glassmorphism dark/light theme, responsive grid, micro-interactions, reduced-motion support. |
| `app.js` | Data-driven catalog, search/filters, modal tabs, SVG pan/zoom, GSAP animations, particle canvas, theme toggle. |
| `projects.json` | Data for all 16 projects (tags, pins, code/diagram/video paths, Wokwi/chart availability). |
| `assets/` | Local copies of cards, hero art, wiring diagrams and the 22 real component SVGs. |
| `projects/` | Local copies of source code, READMEs and diagrams for in-browser viewing. |
| `videos/` | 16 short MP4 walkthroughs. |
| `_headers` / `_redirects` / `404.html` | Cloudflare Pages configuration. |
| `manifest.webmanifest` / `icon.svg` | Installable PWA metadata. |

## External libraries (CDN)

- **GSAP + ScrollTrigger** — hero timeline, scroll parallax, scroll progress and card entrances.
- **Panzoom** — drag/zoom on every real wiring diagram inside the modal.
- **Lucide** — consistent icon system.
- **highlight.js** — syntax highlighting for `.ino` and `.py` source.
- **Chart.js** — used by the two historical dashboards; the site shows their preview art.

All libraries degrade gracefully: without CDN access the catalog, filters, modal, diagrams and videos still work.

## Keeping assets in sync

After changing any diagram, source file or video, run from the repository root:

```bash
bash scripts/sync-site.sh
```

This refreshes the copies inside `site/` so the deployed catalog stays identical to the repository.
