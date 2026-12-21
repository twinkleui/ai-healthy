const deck = document.querySelector('.deck');
const toolbar = document.querySelector('.toolbar');
const canvases = [...deck.querySelectorAll('.canvas')];
const root = document.documentElement;

function fitCanvases() {
  const width = root.clientWidth;
  const gutter = width <= 540 ? 16 : 48;
  const naturalWidth = parseFloat(getComputedStyle(root).getPropertyValue('--width'));
  deck.style.setProperty('--scale', Math.min(1, (width - gutter) / naturalWidth));
  root.style.scrollPaddingTop = toolbar.offsetHeight + 12 + 'px';
}

document.querySelector('#print').addEventListener('click', () => window.print());
window.addEventListener('resize', fitCanvases);
fitCanvases();
