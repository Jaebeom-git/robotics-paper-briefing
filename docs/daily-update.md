# 매일 업데이트 방법

이 문서는 매일 아침 브리핑을 GitHub에 누적하는 절차다. 크론이 매번 긴 지시를 새로 읽지 않도록, 안정적인 규칙은 여기에 두고 크론 본문은 짧게 유지한다.

## 구조

```
index.html            # 껍데기만. 디자인·탭·검색·클러스터링 JS가 들어 있다. 평소에는 안 건든다.
data/index.json       # { updated, total, pending, flow, dates[] } — 날짜 목록(최신이 맨 앞)
data/YYYY-MM-DD.json  # { date, note, papers[] } — 그날 새 논문만
docs/daily-update.md  # 이 문서
docs/sources.md       # 확인할 계정 리스트
README.md             # 첫 화면. 최근 브리핑 목록과 마지막 업데이트일만 갱신한다.
```

## 새 논문이 있을 때 (하루치 작업량: 파일 2~3개만)

1. 새 논문은 **논문의 arXiv 제출일** 기준 파일에 넣는다. 제출일 파일(`data/YYYY-MM-DD.json`)이 있으면 그 `papers` 배열 맨 앞에 추가하고, 없으면 새 파일을 만든다. 브리핑 날짜로 파일을 만들지 않는다. 새 파일의 `note`는 `YYYY-MM-DD 브리핑에서 소개` 형식으로 적는다(YYYY-MM-DD는 브리핑 날짜).
2. `data/index.json`을 갱신한다: `dates`는 제출일 기준 내림차순으로 유지(새 제출일이 있으면 제자리에 끼워 넣는다), `total` 증가, `updated` 오늘 날짜, `flow`는 오늘의 흐름 한 줄로. `briefings`는 실제 브리핑 횟수만 센다(추기·재정리로는 늘지 않는다).
3. `README.md`의 최근 브리핑 목록에 오늘 날짜와 논문 제목을 한 줄 추가하고, 마지막 업데이트일을 바꾼다.
4. 푸시하고 동기화 기록을 갱신한다(아래 참조). `index.html`은 건드리지 않는다.

## 새 소식이 없을 때

새 논문은 추가하지 않는다. 단, 아래 지표 캐시 갱신은 새 소식이 없는 날에도 실행하고, 값이 바뀌면 그 변경만 푸시한다. 채팅에는 `오늘 새 논문 소식 없음` 한 줄과 지표 결과 한 줄(인용/스타 성공·기존값 유지 편수)을 보낸다. 푸시 뒤에는 새 커밋 SHA와 홈페이지 누적 편수·지표 날짜가 로컬과 같은지 확인한 뒤에만 반영을 보고한다.

## 논문 한 편 스키마

```json
{
  "id": "we-dream",
  "title": "WE-Dream — 사람 영상 1만 시간으로 배우는 휴머노이드",
  "date": "2026-12-07",
  "arxiv": "2612.10741",
  "cluster": "월드모델",
  "tags": ["월드모델", "전신제어", "인간영상", "일반화"],
  "summary": "인간 시점 영상만으로 <mark>전신 동작</mark>을 배우는 16B 월드-액션 모델. 실로봇 성공률 <span class='fig'>90.0%</span>",
  "image": "https://…/og.jpg",
  "project": "https://…/",
  "code": "https://github.com/…/…"
}
```

- `id`: 영문 슬러그, 중복 불가. 중복 확인은 `data/index.json`의 날짜 파일들과 `id`·`arxiv`로 한다.
- `summary`: 핵심 한 줄. 핵심 키워드 1개는 `<mark>…</mark>`, 대표 수치 1개는 `<span class='fig'>…</span>`로 감싼다. 그 외 HTML은 쓰지 않는다.
- `project`가 없으면 `null`, `code`가 없으면 `null`을 넣는다. 없는 링크는 만들지 않는다.

## 링크 규칙

- 프로젝트 페이지 링크는 `프로젝트 페이지`라고만 표시한다. `(영상 포함)` 같은 덧붙임은 쓰지 않는다. 영상이 프로젝트 페이지 안에 있으면 링크 하나로 합치고, 같은 URL을 두 번 달지 않는다. 별도 YouTube/Vimeo URL일 때만 `공식 영상`을 따로 단다.
- 영상·프로젝트·코드 URL은 확인된 것만 쓴다. 절대 추측해서 만들지 않는다.
- 공식 영상이 없으면 영상 항목을 빼고, `영상 없음`이라고 적지 않는다. 계정 릴스를 공식 영상으로 둔갑시키지 않고, 무관한 YouTube 영상으로 대체하지 않는다.
- 프로젝트 페이지가 없으면 `프로젝트 페이지 확인 안 됨`이라고 표시한다.

## 미리보기 사진

- 카드마다 1장. 출처 우선순위: 프로젝트 페이지의 `og:image` 또는 비디오 포스터 → 없으면 arXiv HTML 버전의 첫 번째 figure(teaser) 이미지.
- URL은 `curl HEAD`로 200을 확인한 것만 쓴다.

## 코드 링크

- 공개 코드가 확인된 논문만 `코드` 링크를 단다. 프로젝트 페이지나 arXiv에서 `github.com` 링크를 찾아 `curl HEAD`로 200을 확인한다.
- 확인된 코드(2026-12-11 기준): WE-Dream `https://github.com/YueWangWE/WE-Dream`, ViT-H `https://github.com/awfuact/vit-h`, AgentMimic `https://github.com/jasoon-chen/AgentMimic`. Humanoid World는 리뷰 시점에 코드 공개가 없다고 논문에 명시돼 있다.

## 정렬과 인기 지표(인용·스타)

- 페이지는 정렬 버튼 3개를 제공한다: **최신순**(기본, 논문 arXiv 날짜 내림차순), **오래된순**(오름차순), **인기순**.
- 인기 점수 = **인용 수 + 코드 스타 수**. 두 지표는 카드에 그대로 보여서(`인용 N · 코드 ★ M`) 기준이 투명하다. 인용이 없는 논문은 0으로 친다.
- 데이터에는 논문마다 `citations`(인용 수, 모르면 `null`)와 `stars`(코드 스타 수, 코드가 없으면 `null`)를 저장한다. `data/index.json`에는 `metrics_updated`(마지막 측정일)를 둔다.
- **페이지를 열 때마다 실시간 갱신된다.** `index.html`은 열릴 때 Semantic Scholar 배치 API로 인용 수를, GitHub API로 코드 스타 수를 가져와 숫자를 갈아끼운다(1시간 캐시). API가 막히면(429 등) 저장된 값 그대로 보여준다. 브라우저에서 직접 API를 부르므로 서버가 따로 필요 없다. 두 API 모두 CORS를 허용한다(`Access-Control-Allow-Origin: *`).
- **매일 브리핑 실행 시 전체 지표 캐시를 반드시 갱신한다.** 새 논문이 없어도 지표 갱신은 한다. 절차: ① 전체 `data/*.json`에서 모든 논문의 `arxiv`와 `code`를 모은다. ② 인용수는 Semantic Scholar 배치 API(`POST https://api.semanticscholar.org/graph/v1/paper/batch?fields=citationCount`, ids는 `arXiv:<id>` 형식, 50편씩 나눠 호출)로 전체를 측정한다. ③ 스타는 코드가 있는 레포마다 GitHub API(`GET https://api.github.com/repos/<owner>/<repo>` → `stargazers_count`)로 측정한다. ④ 성공한 값은 데이터 파일의 `citations`/`stars` 저장값을 덮어쓰고, 실패한 항목은 기존 저장값을 유지한다(절대 null로 지우지 않는다). ⑤ `data/index.json`의 `metrics_updated`를 오늘 날짜로 갱신하고, 지표만 바뀌어도 푸시해서 홈페이지 캐시가 항상 최신 저장값을 쓰게 한다.
- rate limit 대응: Semantic Scholar 429나 GitHub 403이 뜨면 간격을 두고 나눠서 재시도한다(예: 20초→40초→60초 백오프, 청크 축소). 그래도 실패하면 그 항목만 기존 저장값으로 두고, 브리핑 보고에 몇 편이 갱신됐고 몇 편이 실패했는지 밝힌다. 자주 막히면 무료 API 키를 받아 `S2_API_KEY`로 쓰는 것을 검토한다.
- 주의: 논문이 나온 지 며칠 안 됐을 때는 인용이 거의 0이라 인기순이 큰 의미가 없다. 시간이 지나면서 쌓여야 의미가 생긴다. 스타도 코드가 공개된 논문(2026-12-11 기준 3편)에만 있다.

## BibTeX 인용 파일

- 레포 루트 `robotics-briefing.bib`에 누적 전체 논문의 BibTeX를 둔다. 인용 키는 카드 id와 같고, 제목·저자는 arXiv 메타데이터, 한국어 카드 제목·클러스터·태그는 note/keywords에 남긴다. 홈페이지 정렬 버튼 옆 `BibTeX 다운로드` 버튼이 이 파일을 받는다.
- **매일 브리핑 실행 시 지표 갱신과 함께 재생성한다.** 새 논문이 없는 날도 실행한다: `python3 tools/make_bibtex.py`를 돌려 항목 수가 누적 편수와 같은지 확인한 뒤 다른 변경과 함께 푸시한다. 스크립트가 메타데이터 누락으로 실패하면 기존 파일을 그대로 두고 보고에 밝힌다.

## 클러스터링과 키워드 정규화

- 논문은 6개 클러스터 중 정확히 1개에만 속한다: **전신제어, 월드모델, 에이전트, 조작, 벤치마크, 전이**.
- 분류 규칙(우선순위 순):
  1. **에이전트** — LLM 플래너·에이전틱 의사결정이 핵심 (에이전틱모션, 재계획, VLA, 내비게이션)
  2. **전이** — 다른 로봇·형태로의 정책 전이 (정책전이, 가중치편집)
  3. **조작** — 손·물체 조작이 핵심 (덱스터러스핸드, 스킬합성, 중량물, 제약인식)
  4. **월드모델** — 월드모델·생성 비디오 기반 (월드모델, 비디오투제어, 생성모델)
  5. **벤치마크** — Sim-to-real 벤치마크
  6. 그 외는 **전신제어**
- 키워드는 정규 어휘만 쓴다. 비슷한 말은 하나로 합친다: 전신조작→전신제어, 전신상호작용→사회적상호작용, 로코매니퓰레이션→전신제어. 하드웨어 태그(G1, H2)는 그대로 둔다.
- `index.html`의 JavaScript에도 같은 규칙이 코드로 들어 있어 `cluster`가 없는 항목은 키워드로 자동 분류된다.

## 디자인

- 옵시디언 느낌: 라이트 배경 `#f2f2f2` / 카드 `#ffffff` / 잉크 `#2e3338`, 다크 배경 `#1e1e1e` / 카드 `#262626` / 잉크 `#dcddde`, 포인트 보라 라이트 `#7c3aed` · 다크 `#a882ff`, Noto Sans KR 900 제목 + IBM Plex Mono 날짜·메타·태그, 카드 radius 8px·1px 테두리, 2열 그리드(760px 이하 1열), 키워드는 `#해시태그` 인라인 텍스트, 프로젝트 페이지만 보라 채움 primary, arXiv/코드는 아웃라인, 그라데이션·그림자 없음, 모바일에서 검색 바는 고정하지 않는다.
- 태그는 브리핑 화면에 두지 않고 별도 `태그` 탭에 둔다. 상단 탭은 `브리핑`과 `태그` 두 개뿐이다. 태그 탭의 클러스터 섹션은 카드에서 자동 생성된다.
- 디자인은 `index.html`을 고칠 때만 바뀐다. 데이터만 추가하는 날에는 디자인을 건드리지 않는다.

## 푸시 절차

`/opt/hatch/connectors/github/references/snapshot-push.md` 절차를 따른다. 요약:

```bash
/opt/hatch/bin/github push-files --owner Jaebeom-git --repo robotics-paper-briefing --branch main \
  --message "Daily briefing YYYY-MM-DD" \
  --source-dir /home/hatch/workspace/github/robotics-paper-briefing \
  --paths-file /home/hatch/workspace/github/robotics-paper-briefing-paths.txt
```

- `paths-file`에는 바뀐 파일만 적는 것이 아니라, 레포에 있어야 할 파일 전체 목록을 적는다. 새 날짜 파일이 생기면 목록에 추가한다.
- 푸시 전에 동기화 기록 파일(`/home/hatch/workspace/github/robotics-paper-briefing.muse-github-snapshot-sync.json`)의 마지막 커밋 SHA와 레포 head가 같은지 확인한다. 다르면 멈추고 맞춘다.
- 푸시 성공 뒤에만 동기화 기록에 새 커밋 SHA를 추가한다.
