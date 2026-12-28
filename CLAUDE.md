# MiniGame

빌드 없는 HTML/CSS/JS 미니게임 모음 SPA. Vercel에 저장소 루트를 그대로 배포한다.

## 구조
- `index.html`, `assets/`: 사이트 (목록, 주소 처리, iframe 실행)
- `games.json`: 목록. `slug`, `title`, `description`, `thumbnail`(게임 폴더 기준 경로)
- `games/<slug>/index.html`: 게임. `/<slug>/<sub>` 주소는 `index.html#/<sub>`로 열린다.
- `vercel.json`: 파일이 없는 주소를 `index.html`로 보낸다. `cleanUrls`는 켜지 않는다(게임의 상대 경로가 깨진다).
- `404.html`을 만들지 않는다. 있으면 모든 주소를 `index.html`로 보내는 동작이 꺼진다.

## 게임 규칙
- 게임은 `games/<slug>/` 안의 파일만 쓴다. 다른 게임이나 `assets/`에 의존하지 않는다.
- 게임 안의 경로는 모두 상대 경로로 쓴다.
- slug는 영어 소문자, 숫자, `-`만 쓴다. `assets`, `games`는 쓸 수 없다.
- 터치와 키보드/마우스를 모두 지원하고 화면 크기에 맞춘다.
- `localStorage` 키는 `<slug>:`으로 시작한다.
- 게임을 추가할 때 고치는 공통 파일은 `games.json`뿐이다.

## 게임 내부 화면 전환 (예: `games/sample/game.js`)
- `location.replace('#/' + path)`로 바꾸고 `hashchange`에서 화면을 그린다. `location.hash = ...`는 금지(뒤로 가기가 꼬임).
- 이어서 `parent.postMessage({ type: 'navigate', path }, location.origin)`을 보낸다. `path`는 인코딩하지 않은 문자열.
- 뒤로 가기는 사이트가 해시를 바꿔 알려 주므로 `hashchange`만 처리하면 된다.

## 로컬 실행
`npx wrangler pages dev .` (파일이 없는 주소를 배포 환경처럼 `index.html`로 보낸다)
