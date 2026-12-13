(() => {
  const slides = [...document.querySelectorAll('.slide')];
  const toolbar = document.querySelector('[data-deck-controls]');
  if (!slides.length || !toolbar) return;
  const previous = toolbar.querySelector('[data-prev]');
  const next = toolbar.querySelector('[data-next]');
  const toggle = toolbar.querySelector('[data-toggle]');
  const status = toolbar.querySelector('[data-status]');
  let slide = 0, presenting = false;
  toolbar.hidden = false;
  function refresh() {
    document.body.classList.toggle('presenting', presenting);
    toggle.textContent = presenting ? 'Show all slides' : 'Present one slide';
    toggle.setAttribute('aria-pressed', String(presenting));
    previous.hidden = next.hidden = status.hidden = !presenting;
    previous.disabled = slide === 0;
    next.disabled = slide === slides.length - 1;
    status.textContent = (slide + 1) + ' / ' + slides.length;
    slides.forEach((element, i) => { element.hidden = presenting && i !== slide; });
  }
  function show(n) {
    slide = Math.max(0, Math.min(slides.length - 1, n));
    refresh();
  }
  toggle.addEventListener('click', () => {
    presenting = !presenting;
    const requested = slides.findIndex(el => '#' + el.id === location.hash);
    if (presenting && requested >= 0) slide = requested;
    refresh();
  });
  next.addEventListener('click', () => show(slide + 1));
  previous.addEventListener('click', () => show(slide - 1));
  document.addEventListener('keydown', event => {
    if (!presenting || event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.key === 'ArrowRight') show(slide + 1);
    else if (event.key === 'ArrowLeft') show(slide - 1);
    else if (event.key === 'Escape') { presenting = false; refresh(); }
  });
  window.addEventListener('hashchange', () => {
    const targeted = slides.findIndex(el => '#' + el.id === location.hash);
    if (presenting && targeted >= 0) show(targeted);
  });
  refresh();
})();
