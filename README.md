# SEKDEK LEGAL

Washington civil edition, based on the approved Version 4 Studio archive.
The static site is in `docs/`. No backend, accounts, APIs, third-party fonts or runtime packages are required.

## Local review

From the repository root run `python3 -m http.server 3000 --bind 127.0.0.1 --directory docs`.
Keep the hostname and port consistent to retain browser scores.

## Editing and testing

In `source/` edit the text files and resources.py for course material, shell.html for metadata and navigation, design.css for styles and app.js for interaction. The builder inserts trusted markup directly. Review source changes before building and never feed it user input.

```sh
cd source
python3 build.py
node test.cjs --pieces
node browser.cjs
node review.cjs
python3 check_links.py
```

Python uses the standard library. The last two Node tests require the local server, Playwright and Chromium. Set CHROME to the executable path if different from /usr/bin/chromium. Install Playwright for tests only if missing with `npm install --no-save --package-lock=false playwright`. Link checks use curl. A 000 means no HTTP response from the destination. Inspect redirects, PDFs and effective dates manually.

Commit source and regenerated docs together. The build also produces the standalone course, Markdown manuscript, ten independent lessons in source/lessons and a Studio ZIP including figures and course JSON. Commit these exports with the matching source. Distribute the self-contained HTML files for offline use. Local file storage depends on browser policy. The web edition needs its three adjacent PDFs. Never deploy the entire working directory.

## Future hosting

After editorial clearance and explicit publication approval, select the docs folder on the intended branch for GitHub Pages or use the included Netlify configuration. No hosted build is needed. Keep HTML transformations disabled because the CSP verifies script and style hashes. Test the final subpath, TLS, headers, downloads and privacy disclosures on the chosen host. Netlify header rules do not apply to GitHub Pages. Changing origins does not transfer scores.

The editorial register `LEGAL_VERIFICATION.md` stays outside the web directory. Build it from `source/verification.py`, `source/deadlines.md` and the catalog. Review verification status manually when new evidence arrives. A successful network response alone does not verify law.

Optional accessibility checks use `node accessibility.cjs /path/to/axe.min.js` from source with the same local server. Keep axe-core outside the website. The last review used version 4.14.1.
