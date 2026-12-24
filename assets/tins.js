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

(() => {
  const controls = document.querySelector('#tin-controls');
  if (!controls) return;
  const units = controls.querySelector('.tin-control-line div');
  const shapes = controls.querySelector('.tin-shapes');
  const fields = document.querySelector('#tin-fields');
  const status = document.querySelector('#tin-status');
  const more = document.querySelector('#tin-more');
  const custom = document.querySelector('#tin-custom-link');
  const groups = [...document.querySelectorAll('.tin-results [data-shape]')];
  const labels = {
    Round: ['Diameter', 'Height'],
    Rectangular: ['Length', 'Width', 'Height'],
    Square: ['Side', 'Height']
  };
  const sizes = groups.map(group => [...group.querySelectorAll('.tin-size')].map(link => ({
    link, dims: link.dataset.mm.split(' ').map(Number), check: link.dataset.check === '1',
    request: new URL(link.href).searchParams.get('format')
  })));
  let shape = 'Round';
  let unit = 'mm';
  let expanded = false;
  let values = [];
  const scale = () => unit === 'in' ? 25.4 : 1;
  const display = mm => String(Number((mm / scale()).toFixed(4)));
  function quoteURL(format) {
    return '/quote/?' + new URLSearchParams({family:'Tin containers', format});
  }
  function format(dims) {
    const sides = shape === 'Square' ? [dims[0], ...dims] : dims;
    return (shape === 'Round' ? 'Ø ' : '') + sides.map(display).join(' × ') + ' ' + unit;
  }
  function update() {
    const i = groups.findIndex(group => group.dataset.shape === shape);
    groups.forEach((group, j) => { group.hidden = j !== i; });
    const inputs = [...fields.querySelectorAll('input')];
    const invalid = inputs.some(input => !input.validity.valid);
    const filtering = values.some(value => value != null);
    const ordered = [];
    // Compare nominal envelopes, allowing the long and short edges to swap.
    const target = values.map(value => value ?? 0);
    if (shape === 'Rectangular' && target[0] && target[1] && target[1] > target[0])
      [target[0], target[1]] = [target[1], target[0]];
    for (const item of sizes[i]) {
      item.link.hidden = true;
      if (invalid || (filtering && item.check)) continue;
      const gaps = item.dims.map((mm, j) => target[j] ? mm - target[j] : 0);
      // Allow for the rounding of the four-decimal inch display.
      if (gaps.some(gap => gap < (unit === 'in' ? -0.0013 : -0.000001))) continue;
      ordered.push({...item, distance: Math.hypot(...gaps)});
    }
    ordered.sort((a, b) => Number(a.check) - Number(b.check) || a.distance - b.distance);
    ordered.forEach(({link, dims, request}, j) => {
      link.querySelector('b').textContent = format(dims);
      link.href = quoteURL(unit === 'mm' ? request : request + ' (' + format(dims) + ')');
      link.hidden = !expanded && j >= 4;
      groups[i].append(link);
    });
    const count = ordered.length;
    status.textContent = invalid ? 'Enter positive dimensions to compare sizes.'
      : !count ? 'No standard match. Request a custom size or try smaller dimensions.'
      : filtering ? count + ' possible ' + (count === 1 ? 'match' : 'matches') + ' · closest first'
      : count + ' ' + shape.toLowerCase() + ' reference sizes';
    more.hidden = count <= 4;
    more.textContent = expanded ? 'Show fewer sizes' : 'Show all ' + count + ' sizes';
    const spec = labels[shape].flatMap((label, j) => values[j] == null ? [] :
      [label.toLowerCase() + ' ' + display(values[j]) + ' ' + unit]);
    const request = 'Custom ' + shape.toLowerCase() + ' tin' + (spec.length ? ', ' + spec.join(', ') : '');
    custom.href = quoteURL(request);
    custom.hidden = invalid;
  }
  function drawFields() {
    fields.replaceChildren();
    labels[shape].forEach((name, j) => {
      const label = document.createElement('label');
      label.textContent = name + ' (' + unit + ')';
      const input = document.createElement('input');
      input.type = 'number';
      input.min = '0.0001';
      input.step = 'any';
      input.inputMode = 'decimal';
      input.placeholder = 'Any';
      if (values[j] != null) input.value = display(values[j]);
      input.addEventListener('input', () => {
        values[j] = input.validity.valid && input.value ? input.valueAsNumber * scale() : null;
        expanded = false;
        update();
      });
      label.append(input);
      fields.append(label);
    });
    update();
  }
  for (const group of [units, shapes]) {
    group.addEventListener('click', event => {
      const button = event.target.closest('button');
      if (!button || button.getAttribute('aria-pressed') === 'true') return;
      for (const other of group.children) other.setAttribute('aria-pressed', other === button);
      if (group === units) unit = button.textContent;
      else {
        shape = button.textContent;
        values = [];
        expanded = false;
      }
      drawFields();
    });
  }
  more.onclick = () => {
    expanded = !expanded;
    update();
    if (!expanded) status.scrollIntoView({block:'nearest'});
  };
  document.querySelector('#tin-clear').onclick = () => {
    values = [];
    expanded = false;
    drawFields();
    fields.querySelector('input').focus();
  };
  controls.hidden = status.hidden = false;
  groups.forEach(group => { group.querySelector('h3').hidden = true; });
  drawFields();
})();
