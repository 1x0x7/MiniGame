'use strict';

const BEST_KEY = 'sample:best';
const LIMIT_MS = 5000;
const $ = (id) => document.getElementById(id);

let count = 0;
let endAt = 0; // 0이면 아직 시작 전
let timer = 0;

function readBest() {
  try { return Number(localStorage.getItem(BEST_KEY)) || 0; } catch { return 0; }
}
function saveBest(value) {
  try { localStorage.setItem(BEST_KEY, value); } catch { /* 저장이 막힌 환경 */ }
}

// 화면 전환: 해시는 replace로 바꾸고, 주소 변경은 사이트에 알린다.
function go(path) {
  location.replace(`#/${path}`);
  parent.postMessage({ type: 'navigate', path }, location.origin);
}

function show() {
  const playing = location.hash === '#/play';
  $('home').hidden = playing;
  $('play').hidden = !playing;
  reset();
  $('best').textContent = readBest();
  $(playing ? 'tap' : 'start').focus();
}

function reset() {
  clearInterval(timer);
  count = 0;
  endAt = 0;
  $('tap').disabled = false;
  $('tap').textContent = 0;
  $('status').textContent = '누르면 시작합니다';
}

function tick() {
  const left = endAt - Date.now();
  if (left > 0) {
    $('status').textContent = `${(left / 1000).toFixed(1)}초`;
    return;
  }
  clearInterval(timer);
  $('tap').disabled = true;
  const isBest = count > readBest();
  if (isBest) saveBest(count);
  $('status').textContent = isBest ? `최고 기록! ${count}회` : `끝! ${count}회`;
}

$('tap').addEventListener('click', () => {
  if (!endAt) {
    endAt = Date.now() + LIMIT_MS;
    timer = setInterval(tick, 50);
  }
  $('tap').textContent = ++count;
  tick();
});
$('start').addEventListener('click', () => go('play'));
$('back').addEventListener('click', () => go(''));
$('retry').addEventListener('click', () => { reset(); $('tap').focus(); });
window.addEventListener('hashchange', show);
show();
