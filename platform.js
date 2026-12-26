// The Mac app only runs on a Mac, so everyone else sees "Check a deck" as the main button (.es-not-mac in marketing.css).
// An iPad calls itself a Mac. Macs have no touch screen, which tells them apart. Nothing is stored or sent.
if (!/^Mac/.test(navigator.platform) || navigator.maxTouchPoints > 1) document.documentElement.classList.add('es-not-mac');
