// The Mac app only runs on a Mac, so everyone else sees "Check a deck" as the main button (.es-not-mac in marketing.css).
// An iPad calls itself a Mac. Macs have no touch screen, which tells them apart. Nothing is stored or sent.
if (!/^Mac/.test(navigator.platform) || navigator.maxTouchPoints > 1) document.documentElement.classList.add('es-not-mac');

// Phones get a Menu button (.es-menu in marketing.css). Without JavaScript the links simply stay in view.
document.documentElement.classList.add('es-js');
addEventListener('DOMContentLoaded', () => {
  const nav = document.querySelector('.es-header nav');
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'es-button es-secondary es-menu';
  button.textContent = 'Menu';
  button.setAttribute('aria-expanded', 'false');
  button.onclick = () => button.setAttribute('aria-expanded', nav.parentElement.parentElement.classList.toggle('es-open'));
  nav.before(button);
});
