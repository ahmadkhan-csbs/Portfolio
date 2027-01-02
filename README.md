# Ahmad Khan · Developer portfolio

A browser-based portfolio for my web apps, AI projects and interactive graphics. Try the command palette to explore projects or open the terminal and type `projects`.

[Open the demo](https://ahmad-portfolio-ten-psi.vercel.app/)

[![Desktop view of the portfolio with project navigation and theme controls](docs/preview.jpg)](https://ahmad-portfolio-ten-psi.vercel.app/)

## Explore

Looking for a first contribution? Open [OpenStart](https://ahmadkhan-csbs.github.io/Open-Source-First-Contribution-Finder/) to browse unassigned issues in [Python](https://ahmadkhan-csbs.github.io/Open-Source-First-Contribution-Finder/?lang=Python) or [JavaScript](https://ahmadkhan-csbs.github.io/Open-Source-First-Contribution-Finder/?lang=JavaScript).

- Press **Ctrl+K** or **⌘K** to jump to a section. Press **Escape** to close the palette.
- Try the sorting visualizer or fly the drone through targets on the canvas.
- Open the résumé to print it or save it as a PDF.

## Run locally

From the repository root, start a static server.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open <http://127.0.0.1:8000/>. No build step is required.

The HTML, styles and scripts live in [index.html](index.html). Internet access is needed for hosted libraries, fonts and GitHub data. The [GitHub section](https://ahmad-portfolio-ten-psi.vercel.app/#github-stats) reads public profile counts, recently pushed projects and merged PRs on each page load. PRs are ordered by last update. Each request times out independently after eight seconds. The page keeps static links when GitHub is unavailable or rate limited. No access token is needed.

Discussion highlights are selected manually and link to individual replies. The full discussion search and contribution calendar open on GitHub.

Run `node tests/scripts.cjs` for syntax checks. With Python Playwright and Chromium installed, run `python tests/activity.py` to check API rendering, fallbacks and résumé printing with local fixtures. Set `CHROMIUM_PATH` for a system Chromium.

Guestbook entries stay in the current browser. The contact form sends messages through Formspree. If you fork this project, replace the form endpoint, account links and personal details before publishing.
