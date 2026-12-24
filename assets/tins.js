(() => {
  const section = document.getElementById('tin-designs');
  const filters = section.querySelector('.tin-filters');
  const cards = [...section.querySelectorAll('[data-group]')];
  const dialog = section.querySelector('dialog');
  let visible = cards;
  let index = 0;
  filters.hidden = false;
  filters.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button) return;
    for (const item of filters.children) item.setAttribute('aria-pressed', item === button);
    for (const card of cards) {
      card.hidden = button !== filters.firstElementChild && card.dataset.group !== button.textContent;
    }
    visible = cards.filter(card => !card.hidden);
  });
  if (!dialog.showModal) return;
  function show(position) {
    index = (position + visible.length) % visible.length;
    const card = visible[index];
    dialog.querySelector('img').src = card.href;
    dialog.querySelector('span').textContent = card.textContent.trim();
  }
  cards.forEach(card => card.addEventListener('click', event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    show(visible.indexOf(card));
    dialog.showModal();
  }));
  const [prev, next, close] = dialog.querySelectorAll('button');
  prev.onclick = () => show(index - 1);
  next.onclick = () => show(index + 1);
  close.onclick = () => dialog.close();
  dialog.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') show(index - 1);
    if (event.key === 'ArrowRight') show(index + 1);
  });
})();
