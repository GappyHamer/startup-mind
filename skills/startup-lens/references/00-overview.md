# 개요

폴 그레이엄 계열 창업론 3편을 **웹앱·서비스·애플리케이션을 만드는 관점**으로 재해석한 문서 묶음. `startup-lens` 스킬이 참조하는 본문이다.

원문은 "무엇을 해야 하는가"를 말한다. 이 문서들은 그것이 **리포지토리·스코프·스택·계측 결정에서 뭘 하라는 뜻인지**로 번역한다.

## 원문 → 문서 매핑

| 원문 TXT | 원문 항목 | 재해석 문서 |
|---|---|---|
| 스타트업 아이디어는 어떻게 얻는가 | 1 SISP, 2 누가 원해, 3 좁고 깊게, 4 live in the future, 6 notice, 8 포화 시장, 9 unsexy/schlep | [01. 문제 정의와 아이디어](01-problem-and-ideas.md) |
| 스타트업 아이디어는 어떻게 얻는가 | 7 fast implementation, 토이 프로젝트 | [02. 수요 검증 사다리](02-demand-validation-ladder.md), [03. MVP 스코프와 기술 선택](03-mvp-scope-and-stack.md) |
| 스타트업 시작 가이드 | 1.1~1.2 SISP·자문 질문 | [01. 문제 정의와 아이디어](01-problem-and-ideas.md) |
| 스타트업 시작 가이드 | 1.3 빠른 실행, 2 검증 = Revenue | [02. 수요 검증 사다리](02-demand-validation-ladder.md), [03. MVP 스코프와 기술 선택](03-mvp-scope-and-stack.md) |
| 스타트업 시작 가이드 | 3 첫 고객, 4 고객관리 | [04. 첫 고객과 피드백 루프](04-first-users-and-feedback.md) |
| 스타트업 시작 가이드 | 5 성장, compound growth | [05. 성장 계측과 안티패턴](05-metrics-and-antipatterns.md) |
| 사업의 성장에 도움되지 않는 업무 | 1 CEO 환상, 4 수동 모집, 5 over-engagement, 6 좁은 시장·B2B·lukewarm | [04. 첫 고객과 피드백 루프](04-first-users-and-feedback.md) |
| 사업의 성장에 도움되지 않는 업무 | 6 수동 운영 후 자동화 | [03. MVP 스코프와 기술 선택](03-mvp-scope-and-stack.md) |
| 사업의 성장에 도움되지 않는 업무 | 2 초기 성장, 3 취약성, 7 론칭·파트너십, 8 결론 | [05. 성장 계측과 안티패턴](05-metrics-and-antipatterns.md) |

## 4단계 게이트

문서들은 하나의 흐름을 이룬다. 각 단계는 산출물 하나를 남긴다.

```
G0 문제 정의   →  docs/startup/00-problem.md    →  문서 01
G1 수요 증거   →  docs/startup/01-validation.md →  문서 02
G2 스코프 컷   →  docs/startup/02-mvp-scope.md  →  문서 03
G3 계측·피드백 →  구현 계획의 태스크로           →  문서 04, 05
```

| 게이트 | 통과 질문 | 실패 시 |
|---|---|---|
| **G0** | 실제 겪은 문제인가. 연락 가능한 사람 이름을 댈 수 있는가 | 문제 재정의. 코드 시작 금지 |
| **G1** | 나 말고 다른 사람이 돈이나 반복 사용으로 증명했는가 | 검증 사다리 아래 단으로 내려감 |
| **G2** | build 통에 3개 이하가 남았는가. 6주 안에 나오는가 | 기능을 fake/manual로 강등 |
| **G3** | 계측 5종과 피드백 채널이 론칭 전에 나가는가 | 계측을 기능보다 먼저 배치 |

## 상황별 읽을 문서

| 지금 상황 | 읽을 것 |
|---|---|
| 아이디어는 있는데 만들지 말지 모르겠다 | 01 |
| 만들기로 했는데 진짜 수요가 있는지 모르겠다 | 02 |
| 뭘 만들고 뭘 뺄지 정해야 한다 | 03 |
| 스택을 고르고 있다 | 03 |
| 만들었는데 쓸 사람이 없다 | 04 |
| 피드백이 안 들어온다 | 04 |
| 잘 되는지 판단이 안 된다 | 05 |
| 론칭 직전 최종 점검 | 05 하단 6줄 |

## 스킬과의 관계

스킬 `startup-lens` 가 이 문서들의 실행 장치다. 스킬 본문은 게이트 로직만 담고, 설명이 필요한 시점에만 여기 문서를 읽는다.

스킬은 superpowers 파이프라인과 이렇게 맞물린다.

```
startup-lens (G0·G1·G2)
   → superpowers:brainstorming (설계)
   → superpowers:writing-plans (계획, G3 태스크 포함)
   → superpowers:executing-plans (구현)
   → superpowers:verification-before-completion (G3 확인)
```

## 문서 규칙

- 한국어. 원문 인용은 짧게, 출처 표기
- em dash(U+2014)와 en dash(U+2013) 사용 금지
- 각 문서는 동일 골격: 원문 근거 / 웹앱 관점 재해석 / 산출물·체크리스트 / 코드·아키텍처 함의 / 안티패턴
