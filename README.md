# Portfolio

My personal portfolio site, written in plain HTML, CSS and JavaScript. Live at **[renzo-moises.github.io](https://renzo-moises.github.io)**.

The first version was from 2022. In 2026 I rebuilt it from scratch, keeping the parts I liked: the dark theme with aqua and coral, the "loading data" intro, and the project list.

## What changed from 2022

- **Intro animation:** still says "loading data / displaying data", but it now takes about 2 seconds instead of 5. You can skip it with a click or any key, it only plays on the first visit in a session, and it's turned off for people with reduced motion enabled.
- **Layout:** the header uses `position: sticky` instead of JavaScript that measured the page and switched the nav to fixed. jQuery is gone; it was only used to remove the loader.
- **Skills:** grouped by area rather than a table of "x years", which went out of date every year.
- **Projects:** built from the list in `js/projects.js`, with filters for Web, Data science and Games. Each card links to the live version, the code or the report.
- **Contact form:** the old one used SMTPJS with a token in the page source, where anyone could read it. The new one posts to Formspree. Until that's set up, it opens the visitor's email app instead.

## Files

```
index.html
css/styles.css
js/projects.js   list of projects (edit this to add or change one)
js/main.js       intro, menu, typing effect, project cards, form
laparoscopic.html  case-study page for the MSc project
images/          profile photo + project thumbnails (SVG)
reports/         project write-ups (PDF) linked from the project cards
tools/make-thumbnails.py  regenerates the project thumbnails
```

## Running it locally

No build step: open `index.html` in a browser, or serve the folder with any static server (for example `python3 -m http.server`). GitHub Pages serves the repo root as is.

Renzo Moises Cevallos, 2022 / 2026
