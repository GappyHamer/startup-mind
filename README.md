# startup-mind

**만들기 전에 "만들 이유"를 먼저 통과시키는 Claude Code 스킬.**

폴 그레이엄 계열 창업론(How to Get Startup Ideas / Do Things That Don't Scale)을
웹앱·서비스·애플리케이션을 만드는 관점으로 재해석해서 스킬로 만들었다.

> Claude Code skill that gates you on problem definition, demand evidence, MVP scope,
> and growth instrumentation before you write a line of product code. Korean content.

## 왜

우리가 뭘 만들 때 제일 자주 하는 실수:

```
아이디어 떠오름  →  바로 create-next-app  →  3주 갈아넣음  →  아무도 안 씀
```

원문에서 이걸 **SISP(Solution In Search of Problem)** 라고 부른다.
솔루션을 먼저 만들어두고 거기 맞는 문제를 나중에 찾는 것.

`startup-lens` 는 4개 게이트를 통과하지 못하면 스캐폴딩과 구현 착수를 막는다.

## 4개 게이트

| 게이트 | 통과 질문 | 산출물 |
|---|---|---|
| **G0 문제** | 실제 겪은 문제인가. 연락 가능한 사람 이름을 댈 수 있나 | `docs/startup/00-problem.md` |
| **G1 수요** | 나 말고 다른 사람이 돈이나 반복 사용으로 증명했나 | `docs/startup/01-validation.md` |
| **G2 스코프** | build 통에 3개 이하 남았나. 6주 안에 나오나 | `docs/startup/02-mvp-scope.md` |
| **G3 계측** | 지표와 피드백 채널이 론칭 전에 나가나 | 구현 계획의 태스크 |

### G1 검증 사다리

아래 단을 통과하지 못하면 위로 올라가지 못한다. 코드 0줄로 걸러지는 구간이 대부분이다.

| 단계 | 만드는 것 | 통과 기준 |
|---|---|---|
| L0 | 시트/노션/수동 | 나 말고 다른 사람이 2주 이상 계속 씀 |
| L1 | 랜딩 + 대기자 | 등록자가 후속 연락에 회신함 |
| L2 | 사람이 직접 처리 | 같은 사람이 재요청함 |
| L3 | 코어 기능 MVP | Revenue 또는 주 단위 반복 사용 |

증거 강도: `돈을 냄 > 반복 사용 > 1회 사용 > 가입만 > "좋다"는 말`
오른쪽 둘은 증거로 치지 않는다.

## 설치

```bash
git clone https://github.com/GappyHamer/startup-mind.git
cp -r startup-mind/skills/startup-lens ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/GappyHamer/startup-mind.git
Copy-Item -Recurse startup-mind\skills\startup-lens $env:USERPROFILE\.claude\skills\
```

프로젝트 한정으로 쓰려면 `~/.claude/skills/` 대신 해당 프로젝트의 `.claude/skills/` 에 넣는다.

## 사용법

설치하면 아래 같은 말에 자동으로 걸린다.

- "새 프로젝트 시작하자"
- "이 기능 만들까 말까"
- "MVP 범위 어디까지 잡지"
- "첫 사용자 어떻게 모으지"
- "스택 뭘로 할까"

직접 부르려면 `/startup-lens`.

게이트를 통과하면 대상 프로젝트에 `docs/startup/` 문서 3종이 남고,
그 상태로 구현 단계에 넘어간다.

## superpowers 연동

[superpowers](https://github.com/obra/superpowers) 플러그인과 같이 쓰면 앞단에 붙는다.

```
startup-lens (G0·G1·G2)
  → superpowers:brainstorming            설계
  → superpowers:writing-plans            계획 (G3 계측 태스크 포함)
  → superpowers:executing-plans          구현
  → superpowers:verification-before-completion   G3 확인
```

superpowers 없이도 단독으로 동작한다.

## 안에 뭐가 있나

```
skills/startup-lens/
  SKILL.md                                게이트 로직 (본문)
  references/
    00-overview.md                        전체 흐름, 원문 매핑
    01-problem-and-ideas.md               SISP, 좁고 깊은 우물, schlep filter
    02-demand-validation-ladder.md        L0~L3 검증 사다리
    03-mvp-scope-and-stack.md             build/fake/manual 결정표, 스택 규칙
    04-first-users-and-feedback.md        수동 모집, over-engagement, 온보딩
    05-metrics-and-antipatterns.md        계측 5종, 주간 리뷰, 안티패턴 15종
```

스킬 본문은 게이트 로직만 담고, 상세는 필요한 시점에만 `references/` 에서 읽는다.
컨텍스트를 통째로 잡아먹지 않게 하려는 구조다.

문서마다 골격이 같다: 원문 근거 / 웹앱 관점 재해석 / 산출물·체크리스트 / 코드·아키텍처 함의 / 안티패턴.

## 예시: 안티패턴을 코드베이스 증상으로

훈계가 아니라 리포지토리를 열면 바로 보이는 증상으로 적어뒀다.

| 안티패턴 | 코드베이스 증상 |
|---|---|
| SISP | `00-problem.md` 없이 존재하는 `src/` |
| 넓고 얕은 우물 | 첫 커밋에 멀티테넌시, i18n, RBAC |
| 완벽주의 MVP | 디자인 시스템이 첫 주 작업 |
| 조기 일반화 | 구현체 하나짜리 `interface` |
| 계측 없는 배포 | 가입일 미저장, 이벤트 로그 없음 |
| 자동화된 친절 | 자동 환영 메일만 있고 회신은 0건 |

전체 15종은 [05-metrics-and-antipatterns.md](skills/startup-lens/references/05-metrics-and-antipatterns.md) 하단에 있다.

## 출처

- Paul Graham, *How to Get Startup Ideas*
- Paul Graham, *Do Things That Don't Scale*
- 위 두 편을 정리한 한국어 글들(디시인사이드 테크스타트업 갤러리)

이 저장소의 문서는 위 내용을 **웹앱 구현 관점으로 재해석한 2차 저작물**이다.
원문 텍스트 자체는 포함하지 않는다. 원문은 저자 사이트에서 직접 읽는 것을 권한다.

## 라이선스

MIT. 자유롭게 가져다 쓰고 고치면 된다.
