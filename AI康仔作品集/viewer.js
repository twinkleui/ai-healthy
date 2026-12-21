const deck = document.querySelector('.deck');
const pages = [...deck.querySelectorAll('.slide')];
const contents = document.querySelector('#contents');
const contentsList = document.querySelector('#contents-list');
const readingPage = document.querySelector('#reading-page');
const toolbar = document.querySelector('.toolbar');
const pageNumber = index => String(index + 1).padStart(2, '0');

function fitDeck() {
  const browserWidth = document.documentElement.clientWidth;
  const sideGutter = browserWidth <= 540 ? 16 : 48;
  const canvasWidth = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--canvas-width'));
  deck.style.setProperty('--preview-scale', Math.min(1, (browserWidth - sideGutter) / canvasWidth));
  deck.style.scrollMarginTop = toolbar.offsetHeight + 'px';
  pages.forEach(page => {
    page.style.scrollMarginTop = toolbar.offsetHeight + 12 + 'px';
  });
}

pages.forEach((page, index) => {
  const item = document.createElement('li');
  const link = document.createElement('a');
  const number = document.createElement('span');
  const title = document.getElementById(page.getAttribute('aria-labelledby'));
  number.textContent = pageNumber(index);
  link.href = '#' + page.id;
  link.append(number, title.innerText.replace(/\n/g, ''));
  item.append(link);
  contentsList.append(item);
});

function updateReadingPage() {
  const readingLine = toolbar.offsetHeight + (window.innerHeight - toolbar.offsetHeight) * .42;
  const activeIndex = pages.findLastIndex(page => page.getBoundingClientRect().top <= readingLine);
  readingPage.textContent = pageNumber(Math.max(activeIndex, 0)) + ' / ' + pages.length;
}

let readingFrame = 0;
function queueReadingUpdate() {
  if (readingFrame) return;
  readingFrame = requestAnimationFrame(() => {
    updateReadingPage();
    readingFrame = 0;
  });
}

document.querySelector('#show-index').addEventListener('click', () => contents.showModal());
document.querySelector('#close-index').addEventListener('click', () => contents.close());
contentsList.addEventListener('click', event => {
  if (event.target.closest('a')) contents.close();
});
document.querySelector('#print-deck').addEventListener('click', () => window.print());
window.addEventListener('resize', () => {
  fitDeck();
  queueReadingUpdate();
});
window.addEventListener('scroll', queueReadingUpdate, {passive: true});

fitDeck();
updateReadingPage();
