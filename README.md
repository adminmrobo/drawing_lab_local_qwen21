# 드로잉 연구실 · 로컬 그림편 — 내 컴퓨터에서 Qwen-Image-2.1로 그리기

> 돈을 내지 않고 내 컴퓨터(RTX 5060 Ti 16GB)에서 연구실 캐릭터 그림을 만드는 과정을 해설한다.
> 기존 엔진 **Qwen-Image-Edit-2511**과 새 엔진 **Qwen-Image-2.1**을 같은 조건으로 비교한다.

글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 상태 (2026-12-17)

| 항목 | 상태 |
|---|---|
| 기획안 | [docs/PLAN.md](docs/PLAN.md) |
| 2.1 설치·실행 시험 | 완료 (고양이 시험 2장, 비교 시험 6장 — `assets/img/qwen21_test/`) |
| 2511 레퍼런스 124장 | 작업 지시·기록·축소 그림 확보 (`data/2511_reference/`, `assets/img/ref2511/`) |
| 2.1 1:1판 124장 | 완료 — 2511과 문장·참고 그림·시드 같음, 엔진만 다름 (`assets/img/qwen21_same/`, 한계 목록 `data/limits_same.csv`) |
| 2.1 참고 그림 바꾼 판 | 보조 자료, 1:1 비교 아님 — 124키 × 후보 2 = 248장 (`assets/img/qwen21_altref/`), 짝 목록 `data/pairs_124.csv` |
| 본문 페이지 | 목차 + 1~4부 + 실전 연습장 완성, 표지 5장(GPT 픽셀아트) 반영 (2026-12-17) |

## 폴더

```
index.html, 01~04_*.html, practice/index.html   완성 페이지
build/build.py · build/js_panels.js           빌드(숫자는 data/ 기록에서 계산)
docs/PLAN.md                 기획안
data/2511_reference/         2511로 만든 13편 124장의 jobs·log·실행 파일(v1.0)
assets/img/ref2511/          그 124장의 축소판(WebP, 600×900 안)
assets/img/qwen21_same/      2.1 1:1판 124장(엔진만 다름)
assets/img/qwen21_altref/    2.1 참고 그림·문장 바꾼 판 248장(보조)(키.webp·키__v2.webp, 600×877)
assets/img/qwen21_test/      2.1 첫 시험 그림 8장
data/pairs_124.csv           2511·2.1 짝 목록(키·시드·문장 첫 줄·그림 경로)
local/cmp6/                  2511 vs 2.1 비교 시험 6장 꾸러미
local/p13_21/                13편 124장 2.1판 꾸러미 (같은 키·같은 시드)
```

## 두 엔진

| | Qwen-Image-Edit-2511 | Qwen-Image-2.1 |
|---|---|---|
| 세대 | 1세대(20B) 계열 편집 모델 | 2세대, 생성·편집 한 모델 |
| 서버 | `I:\AI\ComfyUI` · 포트 8188 | `I:\AI\ComfyUI_21` · 포트 8189 |
| 라이선스 | Apache 2.0 | Qwen Research License(연구·평가 목적) |

실행 파일: [ahnboat_lab_explainer · qwen-local-guide](https://github.com/adminmrobo/ahnboat_lab_explainer/tree/main/skills/qwen-local-guide)

## 규칙

- 커밋 작성자·커미터는 adminmrobo(sangsun.ahn@gmail.com)만. Co-Authored-By·Claude-Session 줄을 넣지 않는다.
- 금지어(작성 방침 7절의 세 낱말) 0건. 학술 주장 없이 이 서버에서 본 결과만 적는다.
- 그림 수위는 공통 수위 기준(fruitfly-lab-expressions `specs/CONTENT_RATING.md`)을 따른다.
