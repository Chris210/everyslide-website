# EverySlide website

Official marketing site and presentation accessibility knowledge centre for EverySlide, the free, open-source accessibility checker for slide decks, and home of its web version. Production: [everyslide.co.uk](https://everyslide.co.uk/).

This is a static site. The app and release feed stay in [OpenUXTools](https://github.com/Chris210/OpenUXTools/tree/main/tools/accessible-slides); do not move the [release/update URL](https://chris210.github.io/OpenUXTools/updates/every-slide/).

## Web version

`check/` is the built web version of EverySlide. Do not edit it here. Its source is [`tools/everyslide-web`](https://github.com/Chris210/OpenUXTools/tree/main/tools/everyslide-web) in OpenUXTools, and it uses the same engine as the Mac app.

The workflow `.github/workflows/web-version.yml` runs once a day. It builds the web version from OpenUXTools `main`, runs its checks, and publishes the result here if anything has changed. To publish sooner, open **Actions › Update the web version › Run workflow**. To stop automatic updates, disable that workflow.

If the web version gains or loses a feature, update the FAQ in `index.html` and `privacy/index.html` too.

## Navigation

There is no build step, so the top bar and footer are repeated in every `index.html`. Change them in all of them together. The top bar has two buttons: **Check a deck** (`check/`) and **Download for Mac**. Download is the solid button on a Mac. `platform.js` adds `es-not-mac` to every other device, and `marketing.css` then makes Check a deck the solid one. The same pair, `es-web` and `es-mac`, is in the last panel of the home page and at the end of each guide and the Compare page. On phones, `platform.js` adds a Menu button that shows and hides the links; without JavaScript the links stay in view.

When you change `marketing.css` or `platform.js`, change the `?v=` value on both links in every page, so that browsers fetch the new files.

## Look

Ink means before and blue means after, as in the app icon: use the split `es-stage` panel for before and after pictures. Headings and text both use Atkinson Hyperlegible Next. All greys share one blue hue with the web version.

On the home page, each reading order list is laid out like its slide. `listen.js` reads it aloud with a voice stored on the visitor's device. If there is no such voice, the Listen buttons stay hidden.

## Slide templates

`downloads/everyslide-templates.zip` is offered on the Resources page and opened by Tools › Download Slide Templates in the Mac app, so keep its address. Build it in OpenUXTools with `tools/accessible-slides/templates/source/build.sh`; do not edit it here. The zip and the pictures in `screenshots/templates/` are © 2026 Christopher J. Parker under CC BY-NC 4.0 with an extra permission (see `LICENSE.txt` in the zip). They are not covered by LICENSE-DOCS.

## After every EverySlide release

Update this site each time a new version goes live in the Mac update feed. Describe only what is released.

1. Read the release notes in the [update feed](https://chris210.github.io/OpenUXTools/updates/every-slide/appcast.xml), and the app README at that version.
2. Update the check and adjustment counts. Count what the app shows at level AA; background colour is only in Settings, so leave it out. The counts are in `index.html`, `llms.txt`, `guides/index.html` and the guides (search for the old numbers).
3. Update `softwareVersion` in the structured data in `index.html`.
4. Update any guide or FAQ that the release makes out of date, with its date and `sitemap.xml`. Make the same change to the Markdown guide in OpenUXTools.
5. Check `compare/index.html` against the makers’ current pages, and change its “Last reviewed” date. Use the current version of EverySlide.
6. The lecture totals on the home page come from a run of one version with default Automatic settings. If you run it again, change every figure, the version and the date together.
7. If the screens changed, capture the screenshots again on a Mac.

## Deployment and maintenance

GitHub Pages serves the root of the main branch (no Jekyll build). All 37 guide articles and directory were migrated from OpenUXTools at commit `25b38da1c8a935a4fe08889caeedddd10c6b8fe0`. Keep guide text and documented capabilities consistent with the upstream Markdown in `docs/accessibility/` when editing; this repository is the production marketing site once the domain is connected. Update guide directory, structured data, sitemap and llms.txt when adding guides. Report app issues in the original repository. Website download links still point to Gumroad with distinct UTM tags.

Once the custom domain is verified and HTTPS works, update legacy website links and page-level canonicals/redirects to the corresponding new URLs. Do not alter the parent Open UX Tools site or the native Mac update feed. Submit the dedicated sitemap through Google Search Console and Bing Webmaster Tools.

Visual styles and documentation are copied from Open UX Tools under CC BY 4.0 (LICENSE-DOCS); upstream software remains GPL-3.0. Atkinson Hyperlegible Next is distributed with its SIL Open Font License in fonts/OFL.txt. The app screens and lecture slides on the home page are real captures of EverySlide 1.1.0, made on 27 December 2026 with one of the author's own lectures (large videos removed). `interview-before.webp` and `interview-after.webp` show an example slide made for the site, changed by the 1.0.15 engine with default settings and drawn with LibreOffice. Web images are in `screenshots/case-study/` and store images are in `screenshots/store/`. If the app changes, capture them again and do not redraw them. The lecture photograph is by Candre Mandawe on Unsplash. The knowledge centre preserves the existing attribution and editorial note.
