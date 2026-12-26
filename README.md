# Plush Booth

말랑한 3D 동물 인형을 꾸미고 네컷 사진을 찍는 캐릭터 메이커 — HTML/CSS/JavaScript와 three.js.

**https://yuuuulll35.github.io/plush-booth/**

## 사용법

1. **꾸미기** — 동물 15종의 털색과 이마 줄무늬, 눈(양쪽 색을 다르게도), 얼굴장식, 의상 세트, 옷과 장식을 고른다. 컨셉별로 모아 볼 수 있고, 점·흉터·수염·반창고 같은 붙이는 장식은 끌어서 옮긴다. 안경은 쓰거나 올려 쓴다. 한 명부터 네 명까지
2. **촬영** — 네 컷이나 한 컷을 골라 컷마다 포즈나 춤, 시선, 표정, 소품, 거리, 배경을 정하고 찍는다
3. **네컷** — 펜으로 낙서하고 문구, 날짜, 프레임을 정해 이미지로 저장한다

## 구성

| 파일 | 내용 |
|---|---|
| `src/index.tpl.html`, `src/style.css`, `src/app.js` | 화면, 촬영, 네컷 만들기 |
| `src/doll.js` | 모델을 불러와 잇는 부분: 색, 옷, 장식, 포즈, 표정 |
| `blender/plush-booth/` | 동물, 옷, 소품 모델(GLB)과 얼굴 그림의 원본, 그리고 그것을 만드는 파이썬 파일 |
| `models/` | 원본을 압축한 모델. 화면은 이 파일을 불러온다 |
| `tools/pack.mjs`, `tools/build.py` | 모델을 압축하고 `src/`를 `index.html` 하나로 묶는다 |
| `tools/crew.py` | 로딩 화면의 2D 동물 그림 `src/crew.svg`를 만든다 |
| `tools/thumbs.mjs` | 옷과 장식 고르기 그림 `thumbs.webp`를 만든다 |
| `src/words.txt`, `src/lang.js` | 한국어, 영어, 일본어, 중국어(간체) 글자와 언어 바꾸기. 새 글자는 `한국어\|영어\|일본어\|중국어` 한 줄로 넣는다 |
| `src/icons.js` | 아이콘과 색 목록 |

`npm install` 뒤 `npm run build`를 하면 `models/`와 `index.html`이 만들어진다. 화면은 이 둘로 돌아간다.

## 폰트 · 라이브러리

폰트는 모두 SIL Open Font License 1.1을 따르며, 저장소에 포함되지 않는다.

| 이름 | 쓰임 | 저작권 | 제공 |
|---|---|---|---|
| Pretendard | 화면, 네컷 기본 글씨 | © Kil Hyung-jin | jsDelivr |
| Gaegu | 네컷 손글씨 | © JIKJI SOFT | Google Fonts |
| three.js 0.160.0 | 3D | © three.js authors, MIT | jsDelivr |
