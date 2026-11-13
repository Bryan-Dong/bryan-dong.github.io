# Bingchen (Bryan) Dong · Academic homepage

A private, editorial-style portfolio for Bingchen Dong (董柄辰), Ph.D. student at Tsinghua University.

## Privacy first — IMPORTANT
- **This repository is PRIVATE.** The website is **NOT** configured for public publication.
- The current working version lives on the `main` branch. The repository remains private and no public deployment workflow is configured.
- Do not enable GitHub Pages, create a deployment workflow, or connect a public host until the owner explicitly approves the final launch.
- A public website serves its HTML, CSS, JS and images to visitors even if the source repository stays private.
- GitHub Pages from a PRIVATE repository requires GitHub Pro (or eligible paid/education plan). GitHub Free requires a public source repository; Cloudflare Pages is a possible alternative.

## Files
- `site/index.html` — academic homepage
- `site/photography.html` — photography gallery
- `site/assets/style.css` — charcoal / muted rose / mauve visual identity
- `site/assets/homepage.png` — the owner's original home hero image (right-hand portrait)
- `site/assets/Bingchen_Dong_CV.pdf` — downloadable CV linked in hero, masthead, and floating navigation
- `site/assets/photos/<country>/<city>/` — 23 city photography folders (existing photographs are preserved)
- `site/assets/gallery-manifest.json` — indexed city-photo manifest (33 existing photos indexed as of 2026-11-04)
- `data/publications.json` — reviewed publications
- `scripts/build_gallery.py` — rebuild gallery manifest from uploaded images
- `scripts/build_publications.py` — render journal/conference publication section
- `scripts/sync_openalex.py` — optional ORCID-filtered suggestions; never silently publishes unreviewed records

## Preview privately (no public deployment)
Download the **main** branch as ZIP from GitHub, extract it, then open a terminal in the root folder. On Windows use `py` in place of `python` if appropriate.
```bash
python -m http.server 8080 --directory site
```
Open http://localhost:8080/ (only on your computer). This is a local preview, not a public deployment.

## Upload travel photos later
Place an image (JPG, PNG, WebP or AVIF) in its city folder, e.g.
`site/assets/photos/norway/sogndal/01-fjord-at-sunset.jpg`.
Then run:
```bash
python scripts/build_gallery.py
```
Commit the image and updated `site/assets/gallery-manifest.json` together.
At public-launch time a GitHub Actions build can automate the manifest update.
Do not remove the `.gitkeep` files; Git does not store empty directories.

## Publications
Edit `data/publications.json` and run `python scripts/build_publications.py`. Italic venue names and normal-weight publication titles are intentional. The newly accepted *Communications Engineering* manuscript appears only in News until official publication metadata is available.

Optional: provide an OpenAlex API key locally as `OPENALEX_API_KEY` and run `python scripts/sync_openalex.py`. This produces `data/openalex-suggestions.json` for review; it does not automatically merge uncertain bibliographic records. The ORCID must be confirmed by the owner.

## Before launching
1. Confirm the displayed ORCID, publication authors, DOI, and internship names.
2. Review the accepted-manuscript news wording and awards' unofficial English translations.
3. Add contact details if desired.
4. Confirm the final site visually on both desktop and mobile.
5. Only after explicit approval, choose GitHub Pages (eligible private-repository plan) or a private-repository-compatible host and publish.

All academic website copy is in English, retaining the owner's Chinese name only as requested.

## Source-code privacy
The current homepage uses a general description of supply chain network evolution. The repository must remain private: earlier commits may retain superseded research text in Git history. Inspect history before any change to public visibility.


## Cycling album
A separate "Life on two wheels" section appears on the Photography page. Upload JPG/JPEG, PNG, WebP or AVIF files into `site/assets/photos/cycling/`. A push to `main` triggers the GitHub Pages workflow and automatically regenerates the album manifest, so newly committed cycling photos appear online.

## Optimized homepage portrait
The previous ~12 MB `site/assets/homepage.png` was removed from the current branch. The hero portrait panel stays hidden until you upload a smaller image named `homepage.webp` (recommended), `homepage.avif`, `homepage.jpg`, `homepage.jpeg` or `homepage.png` to `site/assets/`. The page detects these filenames and automatically displays the first supported image it finds.

## Typography
Typography is restored to the exact previous setup of commit 1db60ed: the original style.css and Google Fonts imports (Cormorant Garamond, DM Sans, and Ma Shan Zheng). The separate portraits-and-cycling.css supplies only the newly added photo/cycling layout. Existing italic treatments are preserved.

## Sapphire / Ocean / Neon Jade palette (November 2026)
The design uses Sapphire Blue `#0042AC` for the base, Ocean Blue `#00D3FB` for gradients, Neon Jade `#83FD80` for highlights and white for text. `site/assets/sapphire-ocean.css` contains color-only overrides on both the academic homepage and Photography Gallery, keeping the prior font typography and italics intact.
The homepage now references `site/assets/homepage.png` directly (uploaded, approximately 1 MB); the earlier `homepage.jpg` was removed from the current branch.
