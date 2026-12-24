document.querySelectorAll('.work-gallery').forEach(gallery => {
  const track = gallery.querySelector('.work-track');
  const slides = [...track.children];
  const count = gallery.querySelector('output');
  const controls = gallery.querySelector('.work-controls');
  controls.hidden = false;
  let index = 0;
  function move(step) {
    const next = (index + step + slides.length) % slides.length;
    track.scrollLeft = next * track.clientWidth;
  }
  controls.querySelectorAll('button').forEach((button, i) => {
    button.onclick = () => move(i ? 1 : -1);
  });
  gallery.addEventListener('keydown', event => {
    if (event.target.matches('video') || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    move(event.key === 'ArrowLeft' ? -1 : 1);
  });
  function update() {
    index = Math.round(track.scrollLeft / track.clientWidth);
    count.textContent = (index + 1) + ' / ' + slides.length;
    slides.forEach((slide, i) => {
      slide.inert = i !== index;
      if (slide.inert && slide.matches('video')) slide.pause();
    });
  }
  track.addEventListener('scroll', update);
  update();
});
