# flippdf

A page-flipping PDF viewer for the web. Point it at a PDF and readers can turn the pages like a real brochure. It is plain HTML, CSS and JavaScript: no build step, no server code, nothing loaded from other websites.

## Features

- Realistic page turning by click, drag, swipe or arrow keys
- Two-page spread on desktop, single page on upright phones
- Autoplay, page-turn sound, full screen and PDF download
- Sharp text on high-density screens

## Try it

```bash
python -m http.server 8080
```

Open http://localhost:8080. Opening `index.html` directly from the folder does not work, because browsers block JavaScript modules on `file://`.

## Use your own PDF

1. Put your file in `pdf/`.
2. In `index.html`, change `data-pdf` on `<main>`, the `download` file name and the `<title>`.
3. Change the colors at the top of `css/viewer.css`.

Then upload the folder to any static host, such as GitHub Pages, Netlify or your own server.

Every page is drawn when the viewer opens, so it suits brochures, catalogs and reports. A PDF with hundreds of pages will be slow to open and use a lot of memory.

## Files

| Path | What it is |
|---|---|
| `index.html` | Page and toolbar |
| `js/viewer.js` | Draws the PDF and runs the flipbook |
| `css/viewer.css` | Styles and colors |
| `pdf/anronix_profile.pdf` | Sample document |
| `generate_pdf.py` | Builds the sample document (`pip install reportlab`) |
| `vendor/` | Third-party libraries, included unmodified |

## License

[MIT](LICENSE). You can use, change and sell this software, including in commercial products, as long as you keep the copyright notice.

The libraries in `vendor/` keep their own licenses, which also allow commercial use:

| Library | License |
|---|---|
| [StPageFlip](https://github.com/Nodlik/StPageFlip) 2.0.7 | MIT |
| [PDF.js](https://github.com/mozilla/pdf.js) 6.5.438 | Apache-2.0 |
| Foxit and Liberation fonts (from PDF.js) | See `vendor/pdfjs/standard_fonts/LICENSE_*` |

The Anronix Technologies name and the content of the sample PDF are not covered by the MIT license. Replace them with your own.
