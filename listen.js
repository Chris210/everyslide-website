// "Listen" on the home page reads the example slide aloud in each reading order.
// Only voices stored on the device are used, so nothing is sent. Without one, the buttons stay hidden.
const speech = window.speechSynthesis;
const buttons = [...document.querySelectorAll('.es-listen')];
let voice, playing;

function findVoice() {
  const local = speech.getVoices().filter((v) => v.localService && v.lang.startsWith('en'));
  voice = local.find((v) => /^en[-_]GB/.test(v.lang)) ?? local[0];
  for (const item of [...buttons, document.querySelector('.es-order-note')]) item.hidden = !voice;
}

function stop() {
  playing = undefined;
  speech.cancel();
  document.querySelector('.es-speaking')?.classList.remove('es-speaking');
  for (const button of buttons) button.textContent = 'Listen';
}

function play(button) {
  stop();
  playing = button;
  button.textContent = 'Stop';
  const items = [...button.parentElement.nextElementSibling.children];
  const next = () => {
    document.querySelector('.es-speaking')?.classList.remove('es-speaking');
    const item = items.shift();
    if (!item) return stop();
    item.classList.add('es-speaking');
    const words = new SpeechSynthesisUtterance(item.dataset.say);
    words.voice = voice;
    words.lang = voice.lang;
    // A stopped reading also ends its words, so ignore any that are not the latest.
    words.onend = () => playing === button && latest === words && next();
    words.onerror = () => playing === button && latest === words && stop();
    latest = words;
    speech.speak(words);
  };
  next();
}
let latest;

if (speech) {
  findVoice();
  speech.addEventListener?.('voiceschanged', findVoice);
  for (const button of buttons) button.onclick = () => (playing === button ? stop() : play(button));
  addEventListener('pagehide', stop);
}
