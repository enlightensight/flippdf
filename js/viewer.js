import * as pdfjs from '../vendor/pdfjs/pdf.min.mjs';

pdfjs.GlobalWorkerOptions.workerSrc = new URL('../vendor/pdfjs/pdf.worker.min.mjs', import.meta.url).href;

const RENDER_SCALE = 2; // 2 keeps text sharp on high-density screens
const AUTOPLAY_MS = 3000;

const $ = (id) => document.getElementById(id);
const stage = $('stage');
const pdfUrl = stage.dataset.pdf;

let canvases = [];
let pageRatio = 1; // width / height of the first page
let book = null; // sized by fitBook(); PageFlip fills it
let flip = null;
let portrait = null;
let autoplayTimer = null;
let soundOn = true;
let audio = null;

async function renderPages() {
  const pdf = await pdfjs.getDocument({
    url: pdfUrl,
    standardFontDataUrl: new URL('../vendor/pdfjs/standard_fonts/', import.meta.url).href,
  }).promise;

  for (let n = 1; n <= pdf.numPages; n++) {
    $('status').textContent = `Loading page ${n} of ${pdf.numPages}…`;
    const page = await pdf.getPage(n);
    const viewport = page.getViewport({ scale: RENDER_SCALE });
    const canvas = document.createElement('canvas');
    canvas.width = viewport.width;
    canvas.height = viewport.height;
    await page.render({ canvas, viewport }).promise;
    canvases.push(canvas);
    if (n === 1) pageRatio = viewport.width / viewport.height;
  }
}

// One page at a time on upright phones, two side by side everywhere else.
const isPortrait = () => innerWidth < innerHeight && innerWidth < 700;

function fitBook() {
  const pagesAcross = portrait ? 1 : 2;
  const width = Math.min(stage.clientWidth - 24, (stage.clientHeight - 24) * pageRatio * pagesAcross);
  book.style.width = `${Math.floor(width)}px`;
}

function buildBook(startPage) {
  if (flip) {
    flip.destroy();
    book.remove();
  }
  portrait = isPortrait();

  // PageFlip overwrites the width of its own element, so the size goes on a wrapper.
  book = document.createElement('div');
  const inner = document.createElement('div');
  book.append(inner);
  stage.append(book);
  fitBook();

  const pages = canvases.map((canvas) => {
    const page = document.createElement('div');
    page.className = 'page';
    page.append(canvas);
    inner.append(page);
    return page;
  });

  flip = new St.PageFlip(inner, {
    width: 600 * pageRatio,
    height: 600,
    size: 'stretch',
    // PageFlip shows a single page when the book is narrower than two minWidth pages.
    minWidth: portrait ? Math.floor(book.clientWidth / 2) + 1 : 50,
    maxWidth: 3000,
    minHeight: 50,
    maxHeight: 4000,
    usePortrait: portrait,
    showCover: true,
    startPage,
    maxShadowOpacity: 0.5,
  });
  flip.loadFromHTML(pages);
  flip.on('flip', updateControls);
  flip.on('changeState', (e) => {
    if (e.data === 'flipping') playFlipSound();
  });
  updateControls();
}

function updateControls() {
  const index = flip.getCurrentPageIndex();
  const lastShown = portrait || index === 0 ? index : Math.min(index + 1, canvases.length - 1);
  $('counter').textContent = `${index + 1}${lastShown > index ? `–${lastShown + 1}` : ''} / ${canvases.length}`;
  $('prev').disabled = index === 0;
  $('next').disabled = lastShown >= canvases.length - 1;
  if ($('next').disabled) setAutoplay(false);
}

function setAutoplay(on) {
  clearInterval(autoplayTimer);
  if (on) autoplayTimer = setInterval(() => flip.flipNext(), AUTOPLAY_MS);
  $('autoplay').setAttribute('aria-pressed', on);
}

// A short burst of fading noise, so no sound file is needed.
function playFlipSound() {
  if (!soundOn) return;
  audio ??= new AudioContext();
  const length = audio.sampleRate * 0.25;
  const buffer = audio.createBuffer(1, length, audio.sampleRate);
  const samples = buffer.getChannelData(0);
  for (let i = 0; i < length; i++) samples[i] = (Math.random() * 2 - 1) * 0.08 * (1 - i / length) ** 2;
  const source = audio.createBufferSource();
  source.buffer = buffer;
  source.connect(audio.destination);
  source.start();
}

$('prev').onclick = () => flip.flipPrev();
$('next').onclick = () => flip.flipNext();
$('autoplay').onclick = () => setAutoplay($('autoplay').getAttribute('aria-pressed') !== 'true');
$('sound').onclick = () => {
  soundOn = !soundOn;
  $('sound').setAttribute('aria-pressed', soundOn);
};
$('fullscreen').onclick = () =>
  document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
$('download').href = pdfUrl;

addEventListener('keydown', (e) => {
  if (!flip) return;
  if (e.key === 'ArrowLeft') flip.flipPrev();
  if (e.key === 'ArrowRight') flip.flipNext();
});

addEventListener('resize', () => {
  if (!flip) return;
  // minWidth depends on the size in single-page mode, so that always needs a rebuild.
  if (portrait || isPortrait()) buildBook(flip.getCurrentPageIndex());
  else {
    fitBook();
    flip.update();
  }
});

try {
  await renderPages();
  $('status').remove();
  $('toolbar').hidden = false;
  buildBook(0);
} catch (error) {
  console.error(error);
  $('status').textContent = 'The PDF could not be loaded.';
}
