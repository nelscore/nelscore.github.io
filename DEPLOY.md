# Deploy & update — portfolio

**Live:** https://nelscore.github.io/
**Repo:** https://github.com/nelscore/nelscore.github.io

## Deploy

Push to `main`. GitHub Pages deploys automatically in about 1–2 minutes.

```bash
cd C:\Users\omm12\freelance-kit\portfolio-site
git add .
git commit -m "Update portfolio"
git push origin main
```

Check the build:

```bash
gh api repos/nelscore/nelscore.github.io/pages/builds/latest --jq '.status'
```

## Local preview

```bash
python -m http.server 8080
# http://127.0.0.1:8080/
```

## Before pushing

```bash
python C:\Users\omm12\profile-system\tools\qa_site.py
```

This checks local links, duplicate IDs, images and EN/HI translation coverage. After the deploy, run:

```powershell
powershell -ExecutionPolicy Bypass -File C:\Users\omm12\profile-system\tools\check-live.ps1
```

## Editing content

- **Text / layout:** `index.html`
- **Case studies:** `work/olist.html`, `work/subsight.html`, `work/novamart.html`
- **Resume:** edit `resume.html`, then run `make-resume.ps1`
- **Portfolio PDF:** edit `portfolio-pdf.html`, then run `make-portfolio-pdf.ps1`
- **LinkedIn banner:** edit `freelance-kit\brand\linkedin-banner.html`, then run `make-linkedin-banner.ps1`

Do not edit the PDFs or PNGs directly. Edit the HTML source and regenerate.

## Do not

- Add stock photos or someone else's dashboard screenshots.
- Add fake testimonials or unverified experience.
- Write "110 of 141 churners" — the correct line is **110 of 374 observed churners in the first 141 contacts**.
- Present Power BI as a case study; it is a toolkit skill.

Full system: `C:\Users\omm12\profile-system\PROFILE-SYSTEM.md`.
