# 미니게임 모음

설치와 로그인 없이 브라우저에서 바로 즐기는 미니게임 모음 사이트입니다. PC와 휴대폰에서 모두 할 수 있습니다.

**[바로 플레이하기](https://minigame-lemon-nine.vercel.app)**

## 게임

| | 게임 | 설명 | 조작 |
|---|---|---|---|
| <img src="games/toktok-beat/thumbnail.svg" width="200" alt="톡톡비트 화면"> | **톡톡비트** | 떨어지는 젤리를 음악에 맞춰 치는 60초 리듬게임. 난이도는 쉬움과 보통 | `D` `F` `J` `K` 또는 레인 터치, `Esc`로 일시정지 |
| <img src="games/moon-rabbit/thumbnail.png" width="200" alt="달토끼 떡방아 화면"> | **달토끼 떡방아** | 두 버튼으로 달토끼와 떡을 찧는 리듬게임. 초승달(쉬움), 반달(보통), 보름달(어려움) 세 곡 | `F` `J`, `←` `→` 또는 화면 왼쪽·오른쪽 터치, `Esc`로 일시정지 |
| <img src="games/hamburger/thumbnail.png" width="200" alt="햄버거 가게 화면"> | **햄버거 가게** | 동물 손님의 주문대로 햄버거를 만들고, 번 돈으로 재료와 메뉴를 늘려 가게를 키우는 게임 | 마우스나 터치로 누르고 끌기. 휴대폰은 가로로 돌려서 플레이 |
| <img src="games/sample/thumbnail.svg" width="200" alt="5초 탭 화면"> | **5초 탭** | 5초 동안 버튼을 최대한 많이 누르기. 새 게임을 만들 때 참고하는 예제이기도 합니다 | 클릭, 터치, `Space`, `Enter` |

리듬게임은 소리를 켜고 하세요. 노트와 소리가 어긋나면 게임 시작 화면의 "싱크"(톡톡비트)나 "박자 맞춤"(달토끼 떡방아)으로 조절할 수 있습니다.

최고 점수와 진행 상황은 사용 중인 브라우저에만 저장됩니다. 브라우저 데이터를 지우면 함께 사라집니다.

## 내 컴퓨터에서 실행하기

[Node.js](https://nodejs.org)가 필요합니다. 빌드나 패키지 설치 과정은 없습니다.

```bash
git clone https://github.com/1x0x7/MiniGame.git
cd MiniGame
npx wrangler pages dev .
```

터미널에 나온 주소(보통 `http://localhost:8788`)를 엽니다. `index.html`을 더블클릭해서 열면 게임 목록을 불러오지 못하니 꼭 서버로 실행해 주세요.

## 구조

순수 HTML, CSS, JavaScript로 만들었고 프레임워크는 쓰지 않습니다.

```
index.html        사이트 첫 페이지
assets/           사이트의 목록 화면, 주소 처리, 게임 실행
games.json        게임 목록
games/<slug>/     게임마다 폴더 하나
vercel.json       배포 설정
CLAUDE.md         개발 규칙
```

사이트는 `games.json`을 읽어 목록을 그리고, 고른 게임을 iframe으로 엽니다. 게임끼리는 파일을 공유하지 않아서 하나를 고쳐도 다른 게임에 영향이 없습니다.

## 게임 추가하기

1. `games/<slug>/` 폴더를 만들고 `index.html`과 썸네일을 넣습니다. `slug`는 주소에 쓰이는 이름으로, 영어 소문자, 숫자, `-`만 쓸 수 있습니다.
2. `games.json`에 항목을 추가합니다.

   ```json
   {
     "slug": "my-game",
     "title": "내 게임",
     "description": "목록에 보일 한 줄 설명",
     "thumbnail": "thumbnail.svg"
   }
   ```

3. 로컬에서 실행해 목록과 게임이 잘 열리는지 확인합니다.

게임 안의 경로는 상대 경로로 쓰고, `localStorage` 키는 `<slug>:`으로 시작합니다. 화면 전환과 뒤로 가기 처리까지 포함한 전체 규칙은 [CLAUDE.md](CLAUDE.md)에 있고, 가장 간단한 예제는 [games/sample](games/sample)입니다.

## 글꼴

- 햄버거 가게: [Galmuri](games/hamburger/css/fonts/LICENSE-Galmuri.txt) (SIL Open Font License 1.1)
- 톡톡비트, 달토끼 떡방아: [Jua](games/toktok-beat/fonts/OFL.txt) (SIL Open Font License 1.1)
