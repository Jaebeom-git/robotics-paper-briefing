# 🤖 robotics-paper-briefing

로봇·휴머노이드 논문 매일 브리핑, 날짜순 누적 정리.

> **최신 업데이트:** 2026-12-11 · **누적 논문:** 13편 (+ 확인 중 2편)

| 항목 | 내용 |
| --- | --- |
| **출처** | Instagram `@robotics.n.ai`(Zaid Mahboob) 중심, 비슷한 논문 소개 계정들 (Instagram / Threads / X) |
| **형식** | 논문마다 키워드 3–4개, 핵심 한 줄, 대표 수치 1개(**볼드**), arXiv / 프로젝트 페이지 링크 |
| **영상** | 필수가 아님. 공식 영상이 있는 경우에만, 프로젝트 페이지에서 확인된 것만 링크 |
| **누적** | 새 논문은 날짜별 데이터 파일(`data/YYYY-MM-DD.json`)에 추가, 카드 페이지는 데이터를 읽어 그린다. 기존 논문은 그대로 유지, 중복 없음 |
| **카드** | 논문마다 미리보기 사진 1장, 클러스터 6개로 분류, 태그 탭에서 필터, 검색 가능 |
| **주의** | 프리프린트는 peer review 전일 수 있음 |

## 📂 파일

| 파일 | 설명 |
| --- | --- |
| [`index.html`](index.html) | 카드뉴스 페이지 껍데기 — 디자인·탭·검색·클러스터링만 담고, 내용은 `data/`에서 읽는다 |
| [`data/index.json`](data/index.json) | 날짜 목록, 누적 편수, 이번 흐름 한 줄 |
| [`data/2026-12-11.json`](data/2026-12-11.json) | 날짜별 논문 데이터 (날짜마다 파일 하나) |
| [`docs/daily-update.md`](docs/daily-update.md) | 매일 업데이트 절차, 스키마, 클러스터링·링크 규칙 |
| [`docs/sources.md`](docs/sources.md) | 확인할 계정 리스트 |
| `README.md` | 이 파일 |

카드뉴스 페이지는 `https://jaebeom-git.github.io/robotics-paper-briefing/` 에서 볼 수 있다.

## 구조

매일 업데이트는 작은 데이터 파일만 건드린다. `index.html`은 껍데기라서 디자인 바꿀 때만 고친다. 새 논문이 나오면 `data/YYYY-MM-DD.json`에 한 편만 추가하고, `data/index.json`의 날짜·편수·흐름 한 줄을 갱신하면 끝이다. 자세한 절차는 [`docs/daily-update.md`](docs/daily-update.md)에 있다.

## 🗓️ 최근 브리핑

- **2026-12-11** — WE-Dream, EMBODY, HumiAct, CURRY, DexIC, MuscleMan, ADLIB, BodyHarness, Social Humanoid, RISE, ViT-H, AgentMimic, Humanoid World (13편) + 지난 6개월 추기 14편 (GRAIL, ENPIRE, ASPIRE, RoboTTT, CLIFT, SuperMimic, Movens-Zero, HALO, Toward Agentic Robotics, Agentic Data Curation, Perceptive BFM, GigaBrain-WBC-0.5, PGX, HUMANO)
