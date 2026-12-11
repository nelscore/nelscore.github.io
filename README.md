# nelscore.github.io

![Live](https://img.shields.io/badge/live-nelscore.github.io-0E7C86?style=flat-square)
![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-main-222?style=flat-square&logo=github)

The personal portfolio of **Nelsan Meher**, a data analyst working in SQL, Python, Excel and Power BI.

**Live:** [nelscore.github.io](https://nelscore.github.io/) · **Resume:** [PDF](https://nelscore.github.io/Nelsan-Meher-Resume.pdf) · **LinkedIn:** [nelsan-analyst](https://www.linkedin.com/in/nelsan-analyst/) · **GitHub:** [nelscore](https://github.com/nelscore)

## What is here

| Path | Purpose |
|---|---|
| `index.html` | Home: hero, selected work, about, services, process, contact |
| `work/` | Three case studies: NovaMart, Olist, SUBSIGHT 360 |
| `work/case-study.css` | Shared styling for the case-study pages |
| `resume.html` | Source for the one-page resume PDF |
| `portfolio-pdf.html` | Source for the two-page portfolio PDF |
| `404.html` | GitHub Pages not-found page |
| `sitemap.xml` · `robots.txt` | Search-engine metadata |
| `assets/` | Portrait, OG image, favicon, Three.js |

## Local preview

```bash
python -m http.server 8080
# open http://127.0.0.1:8080/
```

No build step. The site is plain HTML, CSS and JavaScript; Three.js powers the hero visual.

## Before pushing

```bash
python C:\Users\omm12\profile-system\tools\qa_site.py
powershell -ExecutionPolicy Bypass -File C:\Users\omm12\profile-system\tools\check-live.ps1
```

`qa_site.py` checks local links, duplicate IDs, image paths and EN/HI translation coverage. `check-live.ps1` checks the deployed URLs after GitHub Pages finishes.

## Rebuilding the PDFs

```powershell
powershell -ExecutionPolicy Bypass -File C:\Users\omm12\profile-system\tools\make-resume.ps1
powershell -ExecutionPolicy Bypass -File C:\Users\omm12\profile-system\tools\make-portfolio-pdf.ps1
```

The resume must stay **one page**; the portfolio PDF must stay **two pages**. Both scripts fail if the page count changes.

## Deploy

Push to `main`. GitHub Pages builds and deploys automatically, usually within 1–2 minutes. The live site is branch-based (`main` / root), not a custom Actions workflow.

## Content rules

- Every headline metric must match the linked case-study repository.
- SUBSIGHT 360: **110 of 374** observed churners in the first **141 contacts** — never "110 of 141".
- Do not present Power BI as a case study; it is a toolkit skill. The three case studies use Excel, SQL, Python and scikit-learn.
- Keep the "Last updated" line current, or remove it.
- Public email: `nelson.mhr27@gmail.com`. Do not use the git identity address.

Maintenance scripts and the monthly checklist live in the companion local `profile-system` folder.
