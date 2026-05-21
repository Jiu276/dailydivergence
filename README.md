# Daily Divergence

A static lifestyle showcase site similar to [Globora](https://www.globora.site/) — home, popular articles, product highlights, stats, and newsletter sections.

## Structure

- `index.html` — homepage
- `categories/` — category listing pages (`lifestyle.html`, `home-living.html`)
- `articles/` — six long-form articles (each with **4–5 thematic images**)
- `about.html`, `contact.html`
- `css/style.css`, `js/main.js`

## Articles

| Article | Images |
|---------|--------|
| Smart Home Guide 2025 | 5 |
| Kitchen Gadgets 2025 | 4 |
| Healthy Lifestyle Tips | 4 |
| Work Efficiency Rules | 4 |
| Small Space Interior Design | 5 |
| Financial Planning Beginners | 4 |

## Local preview

**Recommended (Windows):** double-click `start-server.bat`, then open:

**http://127.0.0.1:5500/**

Or in PowerShell:

```powershell
cd d:\Blog\dailydivergence
python -m http.server 5500 --bind 127.0.0.1
```

Use `127.0.0.1` instead of `localhost` if you see `ERR_EMPTY_RESPONSE`.

Do not use `https://` — this site is plain HTTP for local preview only.

## Deploy

Upload the folder to any static host (Netlify, Vercel, GitHub Pages, Cloudflare Pages, or your server).

## Images

All pictures are stored locally in `images/` (no external CDN). If thumbnails are missing after clone, run:

```powershell
python tools\fetch_images.py
python tools\copy_fallbacks.py
```

## Pagination

- Page 1: `index.html` (Latest Articles section)
- Page 2: `page-2.html` (six more article cards)

## Customize

- Replace `contact@dailydivergence.com` and branding in HTML
- Add photos under `images/` and update paths in HTML
- Add more pages by copying an article template
