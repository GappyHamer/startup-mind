# startup-mind

**만들기 전에 "만들 이유"를 먼저 확인하는 Codex · Claude Code 스킬.**

폴 그레이엄 계열 창업론(How to Get Startup Ideas / Do Things That Don't Scale)을
웹앱·서비스·애플리케이션을 만드는 관점으로 재해석해서 스킬로 만들었다.

> A Korean-language product validation skill for Codex and Claude Code: define the problem,
> check demand, cut scope, and plan measurement before implementation.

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
| **G0 문제** | 실제 겪은 문제인가. 근거가 있는 사용자 집단인가 | `docs/startup/00-problem.md` |
| **G1 수요** | 나 말고 다른 사람이 돈이나 반복 사용으로 증명했나 | `docs/startup/01-validation.md` |
| **G2 스코프** | build 통에 3개 이하 남았나. 6주 안에 나오나 | `docs/startup/02-mvp-scope.md` |
| **G3 계측** | 지표와 피드백 채널이 론칭 전에 나가나 | 구현 계획의 태스크 |

### G1 검증 사다리

현재 검증 방식에 해당하는 행동 증거를 확인한다. 약한 증거만 있으면 제품을 바로 구현하지 말고 검증 실험을 먼저 한다.

| 단계 | 만드는 것 | 통과 기준 |
|---|---|---|
| L0 | 시트/노션/수동 | 나 말고 다른 사람이 2주 이상 계속 씀 |
| L1 | 랜딩 + 대기자 | 등록자가 후속 연락에 회신함 |
| L2 | 사람이 직접 처리 | 같은 사람이 재요청함 |
| L3 | 코어 기능 MVP | Revenue 또는 주 단위 반복 사용 |

증거 강도: `돈을 냄 > 반복 사용 > 1회 사용 > 가입만 > "좋다"는 말`
가입이나 칭찬만으로는 통과하지 않는다.

## 빠른 시작

`startup-mind`를 클론한 다음, **적용할 프로젝트 루트에서** 아래 명령을 실행한다. 같은 이름의 스킬이 이미 있다면 먼저 백업하거나 변경점을 비교한다. `<checkout>`은 클론한 저장소의 실제 경로다.

### Codex

macOS/Linux:

```bash
mkdir -p .agents/skills/startup-lens
cp -R "<checkout>/skills/startup-lens/." .agents/skills/startup-lens/
```

Windows PowerShell:

```powershell
$source = "<checkout>\skills\startup-lens"
$target = ".agents\skills\startup-lens"
New-Item -ItemType Directory -Path $target -Force | Out-Null
Copy-Item -Path (Join-Path $source '*') -Destination $target -Recurse -Force
```

프로젝트에서 Codex를 열고 `$startup-lens`를 선택한다. 사용자 범위에 설치하려면 각각 `~/.agents/skills/startup-lens` 또는 `$env:USERPROFILE\.agents\skills\startup-lens`를 대상으로 쓴다. 목록에 보이지 않으면 새 세션에서 확인한다. [Codex 스킬 공식 문서](https://learn.chatgpt.com/docs/build-skills)

### Claude Code

위와 같은 방법으로 복사하되 대상만 `.claude/skills/startup-lens`로 바꾼다. 사용자 범위는 `~/.claude/skills/startup-lens`다. 프로젝트에서 Claude Code를 열고 `/startup-lens`를 실행한다.

### 첫 사용

> 한국 소규모 게임팀용 버그 접수 도구를 만들까? 팀원 둘이 좋다고 했지만 실제 사용 기록은 없어. 스캐폴딩 전에 무엇을 확인할지부터 봐줘.

예상: 수요를 미검증으로 표시하고, 실제 팀이 버그를 등록·재요청하는지 관찰할 작은 실험을 제안한다. 이 단계에서 앱 코드를 만들지 않는다. 반대로 이미 반복 사용이 확인됐다면 세 가지 이하의 MVP 기능과 론칭 전에 기록할 지표로 좁힌다. [재현 예시와 검증 방법](docs/verification.md)

superpowers는 선택 사항이다. 설치돼 있으면 게이트 다음에 연결하고, 없으면 현재 에이전트가 직접 구현 계획을 정리한다.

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

## 기여와 사용 사례

설치가 막혔거나 실제 프로젝트의 결정을 바꿨다면 [GitHub Issues](https://github.com/GappyHamer/startup-mind/issues/new/choose)에 남겨 주세요. 무엇을 만들기로 했는지보다, **무엇을 안 만들기로 했는지**와 다시 사용했는지가 특히 도움이 됩니다. 비공개 자료와 개인 정보는 올리지 마세요. 변경 기여는 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요.

## 라이선스

MIT. 자유롭게 가져다 쓰고 고치면 된다.
