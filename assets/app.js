'use strict';

const SITE_TITLE = '미니게임 모음';
const app = document.getElementById('app');
let games = [];
let current = null; // 실행 중인 게임: { slug, frame }

function el(tag, props = {}, ...children) {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
}

// '/ocean/make' -> { slug: 'ocean', sub: 'make' } (sub는 URL 인코딩된 상태)
function parseRoute() {
  const [slug = '', ...rest] = location.pathname.split('/').filter(Boolean);
  return { slug, sub: rest.join('/') };
}

function go(path) {
  if (path === location.pathname) return;
  history.pushState(null, '', path);
  render();
}

function render() {
  const { slug, sub } = parseRoute();
  const game = games.find((g) => g.slug === slug);

  if (game && current?.slug === slug) return syncFrame(sub);
  current = null;
  if (!slug) return renderList();
  if (!game) return renderMessage('페이지를 찾을 수 없습니다.');
  renderGame(game, sub);
}

function renderList() {
  document.title = SITE_TITLE;
  const cards = games.map((g) =>
    el('li', {},
      el('a', { className: 'card', href: `/${g.slug}` },
        el('img', { src: `/games/${g.slug}/${g.thumbnail}`, alt: '', loading: 'lazy' }),
        el('h2', { textContent: g.title }),
        el('p', { textContent: g.description }))));
  app.replaceChildren(
    el('main', { className: 'list' },
      el('h1', { textContent: SITE_TITLE }),
      el('ul', { className: 'cards' }, ...cards)));
}

function renderGame(game, sub) {
  document.title = `${game.title} - ${SITE_TITLE}`;
  const frame = el('iframe', {
    src: `/games/${game.slug}/index.html#/${sub}`,
    title: game.title,
    allow: 'fullscreen; autoplay',
  });
  current = { slug: game.slug, frame };
  frame.addEventListener('load', () => {
    // 브라우저가 iframe의 예전 주소를 복원한 경우 현재 주소에 맞춘다.
    if (current?.frame !== frame) return;
    syncFrame(parseRoute().sub);
    frame.focus();
  });
  app.replaceChildren(
    el('div', { className: 'player' },
      el('header', {},
        el('a', { href: '/', textContent: '← 목록' }),
        el('h1', { textContent: game.title })),
      frame));
}

// 방문 기록을 늘리지 않고 iframe의 화면을 주소에 맞춘다.
// 호스팅이 index.html을 폴더 주소로 넘길 수 있으므로 iframe의 실제 주소에서 해시만 바꾼다.
function syncFrame(sub) {
  const { location: inner } = current.frame.contentWindow;
  if (inner.protocol === 'about:') {
    current.frame.contentWindow.location.replace(
      `${location.origin}/games/${current.slug}/index.html#/${sub}`);
    return;
  }
  const url = new URL(inner.href);
  if ((url.hash || '#/') === `#/${sub}`) return;
  url.hash = `#/${sub}`;
  inner.replace(url.href);
}

function renderMessage(text) {
  document.title = SITE_TITLE;
  app.replaceChildren(
    el('main', { className: 'message' },
      el('p', { textContent: text }),
      el('a', { href: '/', textContent: '목록으로' })));
}

// 사이트 내부 링크는 새로고침 없이 이동한다.
document.addEventListener('click', (e) => {
  const link = e.target.closest('a');
  if (!link || !games.length || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  go(link.pathname);
  scrollTo(0, 0);
});

window.addEventListener('popstate', render);

// 게임이 화면을 바꿨다고 알리면 주소만 바꾼다. 화면은 게임이 이미 바꾼 상태다.
window.addEventListener('message', (e) => {
  if (!current || e.source !== current.frame.contentWindow || e.origin !== location.origin) return;
  if (e.data?.type !== 'navigate' || typeof e.data.path !== 'string') return;
  const sub = e.data.path.split('/')
    .filter((s) => s && s !== '.' && s !== '..')
    .map(encodeURIComponent);
  const path = '/' + [current.slug, ...sub].join('/');
  if (path !== location.pathname) history.pushState(null, '', path);
});

async function start() {
  // 게임 파일이 없으면 호스팅이 이 페이지를 iframe 안에 대신 띄운다.
  if (window !== window.parent) {
    app.textContent = '게임을 불러오지 못했습니다.';
    return;
  }
  try {
    const res = await fetch('/games.json');
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    games = await res.json();
  } catch (err) {
    console.error(err);
    renderMessage('게임 목록을 불러오지 못했습니다. 잠시 후 다시 시도해 주세요.');
    return;
  }
  // '/ocean/' 처럼 끝에 붙은 '/'는 정리한다.
  const { slug, sub } = parseRoute();
  const clean = '/' + [slug, sub].filter(Boolean).join('/');
  if (clean !== location.pathname) history.replaceState(null, '', clean);
  render();
}

start();
