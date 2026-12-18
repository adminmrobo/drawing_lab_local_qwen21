**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 드로잉 연구실 · 로컬 그림편 — 내 컴퓨터에서 Qwen-Image-2.1로 그리기

> 돈을 내지 않고 내 컴퓨터(RTX 5060 Ti 16GB)에서 연구실 캐릭터 그림을 만드는 과정을 해설한다.
> 기존 엔진 **Qwen-Image-Edit-2511**과 새 엔진 **Qwen-Image-2.1**을 같은 조건으로 비교한다.

글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# Drawing Lab · Local Drawing — Drawing with Qwen-Image-2.1 on My Own Computer

> This explains the process of making lab character pictures for free on my own computer (RTX 5060 Ti 16GB).
> We compare the existing engine **Qwen-Image-Edit-2511** and the new engine **Qwen-Image-2.1** under the same conditions.

By Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: use the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is supported, you are moved to that language version. If you open a translated URL, it opens as is.
- Add `?lang=en` to the end of the URL to open directly in that language.
- Translated files are named `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.vi.html) |
<!-- /i18n:langtable -->

## Status (2026-12-17)

| Item | Status |
|---|---|
| Plan | [docs/PLAN.md](docs/PLAN.md) |
| 2.1 install and run test | Done (2 cat test images, 6 comparison test images — `assets/img/qwen21_test/`) |
| 2511 reference set of 124 images | Work instructions, records, and thumbnails secured (`data/2511_reference/`, `assets/img/ref2511/`) |
| 2.1 one-to-one set of 124 images | Done — same sentence, reference images, and seed as 2511; only the engine differs (`assets/img/qwen21_same/`, limits list `data/limits_same.csv`) |
| 2.1 set with changed reference images | Supplementary material, not a one-to-one comparison — 124 keys × 2 candidates = 248 images (`assets/img/qwen21_altref/`), pair list `data/pairs_124.csv` |
| Main pages | Contents + Parts 1–4 + practice room complete, with the 5 cover images (GPT pixel art) reflected (2026-12-17) |

## Folder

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

## Two engines

| | Qwen-Image-Edit-2511 | Qwen-Image-2.1 |
|---|---|---|
| Generation | Generation 1 (20B-class) editing model | Generation 2, one model for generation and editing |
| Server | `I:\AI\ComfyUI` · port 8188 | `I:\AI\ComfyUI_21` · port 8189 |
| License | Apache 2.0 | Qwen Research License (for research and evaluation purposes) |

Executable: [ahnboat_lab_explainer · qwen-local-guide](https://github.com/adminmrobo/ahnboat_lab_explainer/tree/main/skills/qwen-local-guide)

## Rules

- Commit author and committer are adminmrobo (sangsun.ahn@gmail.com) only. Do not add Co-Authored-By or Claude-Session lines.
- Zero banned words (the three words listed in section 7 of the writing policy). Record only the results observed on this server, with no academic claims.
- Image explicitness follows the shared content rating standard (fruitfly-lab-expressions `specs/CONTENT_RATING.md`).

---

<a id="zh"></a>

# 绘图研究室 · 本地绘画篇 — 在我的电脑上用 Qwen-Image-2.1 绘画

> 本文讲解不花钱、在我的电脑（RTX 5060 Ti 16GB）上制作研究室角色图的过程。
> 在相同条件下比较现有引擎 **Qwen-Image-Edit-2511** 与新引擎 **Qwen-Image-2.1**。

作者 · 安尚善（(株)M-Robo 代表）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列有韩文原版及六个外文版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，会自动跳转到该语言版本。若直接访问译文地址，则保持打开。
- 在网址末尾加上 `?lang=en` 之类的参数，可直接以该语言打开。
- 语言版文件名的格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.vi.html) |
<!-- /i18n:langtable -->

## 状态（2026-12-17）

| 项目 | 状态 |
|---|---|
| 企划案 | [docs/PLAN.md](docs/PLAN.md) |
| 2.1 安装与运行测试 | 完成（猫测试 2 张，对比测试 6 张 — `assets/img/qwen21_test/`） |
| 2511 参考图 124 张 | 指令、记录、缩略图已取得（`data/2511_reference/`，`assets/img/ref2511/`） |
| 2.1 1:1 版 124 张 | 完成 — 与 2511 提示词、参考图、种子相同，仅引擎不同（`assets/img/qwen21_same/`，局限清单 `data/limits_same.csv`） |
| 2.1 换参考图版 | 辅助资料，非 1:1 比较 — 124 键 × 候选 2 = 248 张（`assets/img/qwen21_altref/`），配对清单 `data/pairs_124.csv` |
| 正文页面 | 目录 + 第 1～4 部 + 实战练习场已完成，封面 5 张（GPT 像素画）已加入（2026-12-17） |

## 文件夹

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

## 两个引擎

| | Qwen-Image-Edit-2511 | Qwen-Image-2.1 |
|---|---|---|
| 代际 | 第一代（20B）系列编辑模型 | 第二代，生成与编辑一体化模型 |
| 服务器 | `I:\AI\ComfyUI` · 端口 8188 | `I:\AI\ComfyUI_21` · 端口 8189 |
| 许可证 | Apache 2.0 | Qwen Research License（仅限研究与评估用途） |

可执行文件：[ahnboat_lab_explainer · qwen-local-guide](https://github.com/adminmrobo/ahnboat_lab_explainer/tree/main/skills/qwen-local-guide)

## 规则

- 提交作者与提交者仅为 adminmrobo（sangsun.ahn@gmail.com）。不要添加 Co-Authored-By 或 Claude-Session 行。
- 禁用词（作业方针第 7 节中的三个词）出现 0 次。不做学术断言，只记录本服务器上的实际结果。
- 图像的尺度分级遵循通用分级标准（fruitfly-lab-expressions `specs/CONTENT_RATING.md`）。

---

<a id="ja"></a>

# ドローイング研究室・ローカル絵編 — 自分のパソコンでQwen-Image-2.1を使って描く

> お金をかけず、自分のパソコン（RTX 5060 Ti 16GB）で研究室のキャラクター絵を作る過程を解説します。
> 既存のエンジン **Qwen-Image-Edit-2511** と新しいエンジン **Qwen-Image-2.1** を同じ条件で比べます。

執筆 · Ahn Sangsun（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで読めます。

- 選び方：画面上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて来たとき、ブラウザの言語が対応言語であれば、その言語版へ移ります。翻訳版のアドレスから来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.vi.html) |
<!-- /i18n:langtable -->

## 状況（2026-12-17）

| 項目 | 状況 |
|---|---|
| 企画書 | [docs/PLAN.md](docs/PLAN.md) |
| 2.1のインストール・実行テスト | 完了（猫のテスト2枚、比較テスト6枚 — `assets/img/qwen21_test/`） |
| 2511の参考画像124枚 | 作業指示・記録・縮小画像の確保（`data/2511_reference/`、`assets/img/ref2511/`） |
| 2.1の1:1版124枚 | 完了 — 2511と文章・参考画像・シードが同じで、エンジンだけ違う（`assets/img/qwen21_same/`、限界一覧 `data/limits_same.csv`） |
| 2.1で参考画像を変えた版 | 補助資料、1:1比較ではない — 124キー × 候補2 = 248枚（`assets/img/qwen21_altref/`）、組み合わせ一覧 `data/pairs_124.csv` |
| 本文ページ | 目次 + 1〜4部 + 実践練習場を完成、表紙5枚（GPTのドット絵）を反映（2026-12-17） |

## フォルダ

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

## 二つのエンジン

| | Qwen-Image-Edit-2511 | Qwen-Image-2.1 |
|---|---|---|
| 世代 | 1世代（20B）系の編集モデル | 2世代、生成・編集ができる一つのモデル |
| サーバー | `I:\AI\ComfyUI` · ポート 8188 | `I:\AI\ComfyUI_21` · ポート 8189 |
| ライセンス | Apache 2.0 | Qwen Research License（研究・評価目的） |

実行ファイル：[ahnboat_lab_explainer · qwen-local-guide](https://github.com/adminmrobo/ahnboat_lab_explainer/tree/main/skills/qwen-local-guide)

## ルール

- コミットの作成者・コミッターは adminmrobo（sangsun.ahn@gmail.com）のみ。Co-Authored-By・Claude-Session の行は入れない。
- 禁止語（作成方針7節の3語）0件。学術的主張は書かず、このサーバーで見た結果だけを記す。
- 絵の表現レベルは共通基準（fruitfly-lab-expressions `specs/CONTENT_RATING.md`）に従う。

---

<a id="uz"></a>

# Chizma laboratoriyasi · mahalliy rasm qismi — Mening kompyuterimda Qwen-Image-2.1 bilan chizish

> Pul to‘lamasdan, o‘z kompyuterimizda (RTX 5060 Ti 16GB) laboratoriya belgisini yaratish jarayoni sharhlanadi.
> Eski dvigatel **Qwen-Image-Edit-2511** va yangi dvigatel **Qwen-Image-2.1** bir xil shartlarda solishtiriladi.

Muallif: Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreys asl nusxasi va 6 ta tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash oynasi yoki pastki o‘ng burchakdagi 🌐 banner orqali. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi versiyaga o‘tadi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.vi.html) |
<!-- /i18n:langtable -->

## Holat (2026-12-17)

| Band | Holat |
|---|---|
| Reja | [docs/PLAN.md](docs/PLAN.md) |
| 2.1 o‘rnatish va ishga tushirish sinovi | Bajarildi (kuchukcha sinovi 2 ta rasm, solishtirish sinovi 6 ta rasm — `assets/img/qwen21_test/`) |
| 2511 uchun 124 ta mos rasm | Ish ko‘rsatmalari, yozuvlar va kichraytirilgan rasmlar tayyor (`data/2511_reference/`, `assets/img/ref2511/`) |
| 2.1 uchun 124 ta 1:1 varianti | Bajarildi — 2511 bilan matn, mos rasm va seed bir xil, faqat dvigatel boshqa (`assets/img/qwen21_same/`, cheklovlar ro‘yxati `data/limits_same.csv`) |
| 2.1 uchun mos rasmi almashtirilgan variant | Qo‘shimcha material, 1:1 solishtirish emas — 124 kalit × 2 nomzod = 248 rasm (`assets/img/qwen21_altref/`), juftliklar ro‘yxati `data/pairs_124.csv` |
| Asosiy sahifalar | Mundarija + 1–4 qism + amaliy mashq maydoni tayyor, muqova 5 rasm (GPT piksel-art) kiritilgan (2026-12-17) |

## Papka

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

## Ikki dvigatel

| | Qwen-Image-Edit-2511 | Qwen-Image-2.1 |
|---|---|---|
| Avlod | 1-avlod (20B) tahrirlash modeli | 2-avlod, yaratish va tahrirlash uchun bitta model |
| Server | `I:\AI\ComfyUI` · port 8188 | `I:\AI\ComfyUI_21` · port 8189 |
| Litsenziya | Apache 2.0 | Qwen Research License (tadqiqot va baholash maqsadida) |

Ijro fayli: [ahnboat_lab_explainer · qwen-local-guide](https://github.com/adminmrobo/ahnboat_lab_explainer/tree/main/skills/qwen-local-guide)

## Qoidalar

- Commit muallifi va committer faqat adminmrobo(sangsun.ahn@gmail.com) bo'lsin. Co-Authored-By va Claude-Session qatorlarini qoʻshmang.
- Taqiqlangan soʻzlar (yozish tamoyillarining 7-bandidagi uchta soʻz) 0 ta. Ilmiy da'volarsiz, faqat shu serverda koʻrilgan natijalar yoziladi.
- Rasmlardagi tasvir darajasi umumiy daraja mezoniga (fruitfly-lab-expressions `specs/CONTENT_RATING.md`) amal qiladi.

---

<a id="ru"></a>

# Исследовательская студия рисования · Глава о локальной графике — рисуем на своём компьютере с Qwen-Image-2.1

> Разбирается процесс создания иллюстраций персонажей лаборатории на своём компьютере (RTX 5060 Ti 16GB) без оплаты.
> Сравниваются существующий движок **Qwen-Image-Edit-2511** и новый **Qwen-Image-2.1** при одинаковых условиях.

Автор · Ahn Sangsun (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском языке (оригинал) и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы открыли адрес переводной версии, она откроется как есть.
- Добавьте в конец адреса `?lang=en`, например, чтобы сразу открыть страницу на нужном языке.
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.vi.html) |
<!-- /i18n:langtable -->

## Статус (2026-12-17)

| Пункт | Статус |
|---|---|
| План | [docs/PLAN.md](docs/PLAN.md) |
| Проверка установки и запуска 2.1 | Готово (тестовые кошки 2 картинки, тест сравнения 6 картинок — `assets/img/qwen21_test/`) |
| Референсы 2511, 124 картинки | Задания, журнал и уменьшенные картинки собраны (`data/2511_reference/`, `assets/img/ref2511/`) |
| Версия 2.1 один к одному, 124 картинки | Готово — текст, опорные картинки и зерна совпадают с 2511, отличается только движок (`assets/img/qwen21_same/`, список ограничений `data/limits_same.csv`) |
| Версия 2.1 с заменённой опорной картинкой | Вспомогательный материал, не сравнение один к одному — 124 ключа × 2 кандидата = 248 картинок (`assets/img/qwen21_altref/`), список пар `data/pairs_124.csv` |
| Страницы разделов | Оглавление + части 1–4 + практикум готовы, обложки 5 картинок (пиксельная графика GPT) учтены (2026-12-17) |

## Папка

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

## Два движка

| | Qwen-Image-Edit-2511 | Qwen-Image-2.1 |
|---|---|---|
| Поколение | Модель редактирования 1-го поколения (серия 20B) | Модель 2-го поколения, генерация и редактирование в одной модели |
| Сервер | `I:\AI\ComfyUI` · порт 8188 | `I:\AI\ComfyUI_21` · порт 8189 |
| Лицензия | Apache 2.0 | Qwen Research License (для исследований и оценки) |

Исполняемый файл: [ahnboat_lab_explainer · qwen-local-guide](https://github.com/adminmrobo/ahnboat_lab_explainer/tree/main/skills/qwen-local-guide)

## Правила

- Автор и коммитер коммитов — только adminmrobo (sangsun.ahn@gmail.com). Строки Co-Authored-By и Claude-Session не добавляются.
- Запрещённых слов (три слова из раздела 7 политики написания) — 0. Научных утверждений нет, описываются только результаты, полученные на этом сервере.
- Уровень откровенности изображений следует общим правилам (fruitfly-lab-expressions `specs/CONTENT_RATING.md`).

---

<a id="vi"></a>

# Phòng nghiên cứu vẽ · phần ảnh cục bộ — Vẽ bằng Qwen-Image-2.1 trên máy tính của bạn

> Giải thích quá trình vẽ nhân vật phòng nghiên cứu trên máy tính của tôi (RTX 5060 Ti 16GB) mà không tốn tiền.
> So sánh động cơ cũ **Qwen-Image-Edit-2511** với động cơ mới **Qwen-Image-2.1** trong cùng điều kiện.

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo) · [Giới thiệu tác giả](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên menu đầu trang hoặc biểu tượng 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản dịch đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem trực tiếp |
|---|---|---|
| 한국어 | `index.html` | [Xem trực tiếp](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.html) |
| English | `index.en.html` | [Xem trực tiếp](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.en.html) |
| 中文 | `index.zh.html` | [Xem trực tiếp](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem trực tiếp](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem trực tiếp](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.uz.html) |
| Русский | `index.ru.html` | [Xem trực tiếp](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem trực tiếp](https://adminmrobo.github.io/drawing_lab_local_qwen21/index.vi.html) |
<!-- /i18n:langtable -->

## Trạng thái (2026-12-17)

| Hạng mục | Trạng thái |
|---|---|
| Kế hoạch | [docs/PLAN.md](docs/PLAN.md) |
| Thử cài đặt và chạy 2.1 | Hoàn tất (thử mèo 2 ảnh, thử so sánh 6 ảnh — `assets/img/qwen21_test/`) |
| 124 ảnh tham chiếu 2511 | Đã soạn chỉ thị, ghi chép và thu nhỏ ảnh (`data/2511_reference/`, `assets/img/ref2511/`) |
| 124 ảnh 1:1 của 2.1 | Hoàn tất — cùng câu lệnh, ảnh tham chiếu, seed với 2511, chỉ khác động cơ (`assets/img/qwen21_same/`, danh sách giới hạn `data/limits_same.csv`) |
| Bản 2.1 đổi ảnh tham chiếu | Tài liệu phụ, không phải so sánh 1:1 — 124 khóa × 2 ứng viên = 248 ảnh (`assets/img/qwen21_altref/`), danh sách cặp `data/pairs_124.csv` |
| Trang nội dung | Hoàn thành mục lục + Phần 1–4 + phòng luyện tập thực hành, đã đưa 5 ảnh bìa (pixel art GPT) vào (2026-12-17) |

## Thư mục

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

## Hai động cơ

| | Qwen-Image-Edit-2511 | Qwen-Image-2.1 |
|---|---|---|
| Thế hệ | Mô hình chỉnh sửa thế hệ 1 (20B) | Thế hệ 2, một mô hình vừa tạo vừa chỉnh sửa |
| Máy chủ | `I:\AI\ComfyUI` · cổng 8188 | `I:\AI\ComfyUI_21` · cổng 8189 |
| Giấy phép | Apache 2.0 | Qwen Research License (dành cho nghiên cứu và đánh giá) |

Tệp thực thi: [ahnboat_lab_explainer · qwen-local-guide](https://github.com/adminmrobo/ahnboat_lab_explainer/tree/main/skills/qwen-local-guide)

## Quy tắc

- Chỉ adminmrobo (sangsun.ahn@gmail.com) được đứng tên tác giả và người commit. Không thêm dòng Co-Authored-By hay Claude-Session.
- 0 lần xuất hiện từ cấm (ba từ ở mục 7 của nguyên tắc viết). Không đưa ra tuyên bố học thuật, chỉ ghi kết quả đã thấy trên máy chủ này.
- Mức độ hình ảnh tuân theo tiêu chuẩn chung (fruitfly-lab-expressions `specs/CONTENT_RATING.md`).
