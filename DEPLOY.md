# Portfolio site deploy karna (GitHub Pages)

Aapka GitHub username `nelscore` hai. Sabse clean URL ke liye repo ka naam exactly ye rakhein:

```
nelscore.github.io
```

Phir site live hogi: **https://nelscore.github.io**

---

## Option A — Web browser se (sabse easy)

1. GitHub pe login karein → **New repository**
2. Repository name: `nelscore.github.io`
3. Visibility: **Public** → **Create repository**
4. **Add file → Upload files**
5. Is folder se `index.html`, `print-portfolio.html`, aur poora `assets` folder upload karein (`three.min.js` zaroori hai; `nelsan.jpg` jab photo ready ho)
6. Commit message: `Add portfolio site` → **Commit changes**
7. **Settings → Pages**
8. Source: **Deploy from a branch** · Branch: **main** · Folder: **/(root)** → **Save**
9. 1–2 minute baad **https://nelscore.github.io** kholein

---

## Option B — Git command line se

```bash
cd C:\Users\omm12\freelance-kit\portfolio-site
git init
git add .
git commit -m "Add portfolio site"
git branch -M main
git remote add origin https://github.com/nelscore/nelscore.github.io.git
git push -u origin main
```

Phir Settings → Pages → Deploy from a branch → `main` / root → Save.

---

## Custom domain (optional, baad mein)

Domain kharidna ho (₹800–₹1,200/saal) to:
- Repo → Settings → Pages → Custom domain
- DNS mein `CNAME` record: `www` → `nelscore.github.io`
- "Enforce HTTPS" ON

Abhi zaroori nahi. `nelscore.github.io` professional lagta hai.

---

## Deploy ke baad checklist

- [ ] Site mobile pe kholein — menu button kaam kar raha hai?
- [ ] `EN` / `हिं` toggle aur `₹` / `$` toggle dono kaam kar rahe hain?
- [ ] Teeno GitHub project links khulte hain?
- [ ] Email, phone aur WhatsApp buttons sahi khulte hain?
- [ ] LinkedIn URL sahi hai?
- [ ] `print-portfolio.html` kholein → `Ctrl+P` → **Save as PDF** — exactly 2 pages mein aa raha hai?
- [ ] Photo add ki hai? `assets/nelsan.jpg` (square, 800×800+) — nahi to "NM" monogram dikhega.
- [ ] Page speed: browser DevTools → Lighthouse (optional)

---

## Site update kaise karein

- Text badalna ho: `index.html` edit karein → GitHub pe file upload/replace → commit → 1 min mein live.
- Naya project add karna ho: `#work` section mein ek aur `<article class="project">` copy karke content badal dein.
- Price badalna ho: `price` spans mein **dono** `data-inr` aur `data-usd` values edit karein — warna currency toggle purani price dikhayega.

---

## Kya na karein

- Stock photos ya kisi aur ke dashboard screenshots na daalein.
- Fake testimonials na likhein.
- "5+ years experience" na likhein — verification ke waqt awkward hota hai.
- Client ka real data site pe na daalein.
