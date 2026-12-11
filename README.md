# 🤖 robotics-paper-briefing

로봇·휴머노이드 논문 매일 브리핑, 날짜순 누적 정리.

> **최신 업데이트:** 2026-12-11 · **누적 논문:** 27편 (+ 확인 중 2편)

**홈페이지:** https://jaebeom-git.github.io/robotics-paper-briefing/

## Agent 규칙

- 새 논문은 논문의 arXiv 제출일 기준 `data/YYYY-MM-DD.json`에 넣는다. 브리핑 날짜로 파일을 만들지 않는다.
- `data/index.json`: `dates`는 제출일 내림차순, `total`·`updated`·`flow` 갱신. `briefings`는 실제 브리핑 횟수만 센다.
- 링크는 확인된 URL만 쓴다. 절대 추측하지 않는다. 프로젝트 페이지는 `프로젝트 페이지`라고만 표시하고 `(영상 포함)` 같은 덧붙임은 쓰지 않는다.
- 공식 영상이 없으면 영상 항목을 빼고, `영상 없음`이라고 적지 않는다. 계정 릴스를 공식 영상으로 둔갑시키지 않는다.
- 코드 링크는 공개 레포가 확인된 논문만. `curl HEAD` 200 확인.
- 미리보기 사진은 카드마다 1장. 프로젝트 페이지 `og:image` → 없으면 arXiv HTML 첫 번째 figure. `curl HEAD` 200 확인.
- 클러스터는 6개 중 정확히 1개: 전신제어, 월드모델, 에이전트, 조작, 벤치마크, 전이. 우선순위: 에이전트 → 전이 → 조작 → 월드모델 → 벤치마크 → 전신제어.
- 키워드 정규화: 전신조작→전신제어, 전신상호작용→사회적상호작용, 로코매니퓰레이션→전신제어. 하드웨어 태그(G1, H2)는 그대로 둔다.
- 새 소식이 없으면 아무 파일도 건드리지 않는다.
- 자세한 절차: [docs/daily-update.md](docs/daily-update.md) · 확인할 계정: [docs/sources.md](docs/sources.md)
