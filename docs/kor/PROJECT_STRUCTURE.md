# 저장소 구조 & 작성 가이드

## 폴더 구조

```
posts/
  YYYY/
    MM/
      #NNN_post-slug/
        index.ko.md
        index.en.md
        images/
          thumbnail.png
          thumbnail.en.png
          01-body-image.png
          01-body-image.en.png
templates/
  shared-post-template.ko.md
  shared-post-template.en.md
```

각 글은 언어별 Markdown 파일(`index.ko.md` → Velog, `index.en.md` → Medium)과 언어별 이미지를 하나의 폴더에 함께 보관합니다. 폴더명은 해당 주차 개체의 코딩 도감 번호(세 자리, 게임 codigdex의 `dexNumber`와 동일)를 접두사로 붙인 `#NNN_post-slug` 형식을 사용합니다(예: `#001_git`). 셸에서는 경로를 따옴표로 감쌉니다. Markdown에서는 `./images/파일명` 형태의 상대 경로를 사용합니다.

## 에이전트 설정 (`.agents/`)

Claude와 Codex가 이 저장소에서 함께 따르는 규칙은 `.agents/` 아래에 역할별로 나눠 둡니다. Codex는 `AGENTS.md`, Claude Code는 `CLAUDE.md`에서 같은 공용 자산을 참조합니다.

| 폴더 | 역할 | 예 |
| --- | --- | --- |
| `.agents/rules/` | 주제 하나당 파일 하나인 공용 규칙 | `shared-series-voice.md`, `shared-images.md`, `shared-git-pr-policy.md`, `shared-tracking.md` |
| `.agents/skills/` | 공용 절차 | `shared-weekly-post`, `shared-weekly-images`, `shared-publish-followup`, `shared-chapter-release` |
| `.agents/hooks/` | 공용 검사와 Git·에이전트별 어댑터 | `shared-guards.py`, `shared-secrets.py`, `shared-git-hook.py`, `claude-guard.py`, `codex-guard.py` |
| `.agents/agents/` | Claude 전용 서브에이전트 | `claude-post-checker.md`, `claude-tracker-auditor.md` |

지원 자산은 Claude·Codex 공용이면 기본적으로 `shared-<name>`, 특정 에이전트 전용이면 `claude-<name>` 또는 `codex-<name>`을 사용합니다. 스킬과 플러그인은 하위 폴더명에 접두사를 붙이고, `README.md`, `SKILL.md`, 필수 매니페스트 이름은 유지합니다.

## 실행 코드와 검증의 경계

| 위치 | 책임 | 인증 정보 |
| --- | --- | --- |
| `posts/`, `references/`, `templates/` | 글·이미지·작성 재료 | 저장하지 않음 |
| `docs/kor/`, `docs/eng/` | 사람을 위한 구조·운영 설명 | 저장하지 않음 |
| `.agents/rules/`, `.agents/skills/` | 공용 정책과 작업 절차 | 값 대신 환경변수 이름만 기재 |
| `.agents/hooks/` | 네트워크 없이 실행하는 정책 검사 | 필요 없음 |
| `.claude/`, `.codex/` | 호스트별 훅 연결 | 개인 토큰·훅 신뢰 상태를 커밋하지 않음 |
| `.github/scripts/`, `.github/workflows/` | GitHub 자동화와 검증 진입점 | 외부 연동 단계에서만 Actions secrets 사용 |
| `tests/shared-test-repository.py` | 임시 저장소를 이용한 회귀 테스트 | 가짜 값만 사용, 외부 API 호출 없음 |

정책 변경은 [.agents/rules/shared-security.md](../../.agents/rules/shared-security.md)에 기록하고, 호스트별 어댑터에는 입력·출력 변환만 둡니다. 기존 skill 전용 스크립트는 해당 skill 옆에 유지합니다. 파일을 옮기기 전에 호출 경로와 소유한 절차를 함께 확인합니다.

### 로컬 검증

Git, POSIX 셸(Windows에서는 Git Bash), Python 3.11+, Node.js 22+가 필요합니다. Windows의 Microsoft Store 실행 별칭만 있는 상태는 Python 설치로 간주하지 않습니다.

```bash
python --version
git config --local core.hooksPath .agents/hooks/git
python -B tests/shared-test-repository.py
node --test tests/shared-test-pr-automation.cjs
python -B .github/scripts/shared-check-repository.py
```

Git 훅은 staged 파일을 읽고, Python·어댑터가 없거나 Git 검사에 실패하면 작업을 차단합니다. `Repository checks` CI는 인증 정보 없이 현재 파일의 비밀값 패턴, 필수 메타데이터, 한·영 파일 쌍과 발행일·상태 일치, 이미지 경로, PNG 시그니처를 검사합니다. PNG 시그니처 검사는 이미지의 완전한 디코딩 검증을 대신하지 않습니다. 비밀값 검사는 알려진 일부 형식을 대상으로 하며, 과거 이력 전체나 임의의 비밀번호를 검사했다고 보고하면 안 됩니다.

Codex는 Bash와 `apply_patch`를 전용 어댑터로 검사합니다. 새 프로젝트 훅은 검토·신뢰해야 자동 실행됩니다. VS Code에서는 Codex 설정 화면의 왼쪽 **Hooks** 메뉴(`MCP servers` 아래)에서 확인합니다. `/hooks`는 **Codex CLI 안에서** 입력하는 명령이며 일반 셸이나 VS Code 명령 팔레트의 명령이 아닙니다. Codex의 승인 알림은 문맥으로 전달되며 자동 승인이나 완전한 차단 경계를 뜻하지 않습니다. 사용자 전역 GitKraken 훅·MCP와 기업 보안 래퍼는 프로젝트 설정과 분리해서 보존합니다.

### GitLens와 GitKraken 활용

macOS의 **GitKraken Desktop**에서는 `Open repository`로 로컬 저장소를 엽니다. 상단에서 저장소·현재 브랜치를 확인하고, 가운데 그래프의 커밋을 선택해 변경 파일과 병합 이력을 확인합니다. GitHub 연결 없이도 로컬 이력을 볼 수 있습니다. 실제 PR 검사는 GitHub → 해당 PR → **Checks**, 실행 기록은 **Actions**에서 확인합니다. Desktop 설치만으로 에이전트 활동 훅·MCP 연결이 검증되는 것은 아닙니다.

아래 표는 편집기 확장인 **GitLens**의 안내입니다. `gk.exe`는 Windows 예시이므로 macOS에 그대로 적용하지 않습니다.

| 목적 | 보는 위치 | 활용 방법 |
| --- | --- | --- |
| 현재 수정 검토 | GitLens Commit Graph 맨 위 `WIP` → 아래 `Working Changes`의 파일 목록 | 파일을 선택해 변경 전후 비교. 체크박스는 staging 동작이므로 단순 열람과 구분 |
| 커밋·브랜치 추적 | `Ctrl+Shift+P` → `GitLens: Show Commit Graph View` | 커밋을 선택해 파일·병합 이력 확인 |
| Codex 작업 상태 보기 | GitLens의 `Working Changes` → `AGENTS` | 활성 세션과 과거 세션 확인. `past`는 종료된 기록이며 실시간 연결 성공을 뜻하지 않음 |
| 훅 검토 | Codex 설정 → `Hooks`; CLI에서는 `/hooks` | GitKraken의 `gk.exe ... ai hook run --host codex`와 프로젝트 정책 훅을 구분해 검토 |
| PR 대시보드 | `GitLens: Open Integrations Settings`에서 GitHub 연결 확인 → `GitLens: Open Launchpad` | GitKraken 계정 로그인과 서비스 연결은 별도. Launchpad의 Pro 요건도 확인 |

MCP 연결은 에이전트가 Git 도구를 호출하는 경로이고, 훅 연결은 작업 이벤트를 GitLens에 표시하는 경로입니다. MCP 조회 성공만으로 활성 세션 표시까지 검증됐다고 보고하지 않습니다. 이 채팅에서는 “GitKraken으로 변경 파일 요약”, “develop과 비교”, “변경을 커밋 단위로 나눌 계획만 작성”처럼 요청할 수 있습니다. 커밋·푸시·PR 생성·병합은 기존 권한 규칙을 따릅니다. 코드 수정은 같은 로컬 저장소를 읽는 GitLens의 변경 목록에 반영됩니다.

참고: [Codex 훅](https://learn.chatgpt.com/docs/hooks), [GitLens 시작 가이드](https://help.gitkraken.com/gitlens/gitlens-start-here/).

### PR 자동 점검

감사 실행은 먼저 열린 동일 저장소 PR을 찾고, 워크플로 완료 이벤트의 커밋이 현재 PR과 일치하는지 확인합니다. 대상이 없으면 감사 작업을 생략하고, 대상이 있으면 이벤트 종류와 관계없이 PR 번호로 실행을 묶습니다. 닫힌 PR과 `main`·`develop`의 단순 push 완료에는 전체 감사를 반복하지 않습니다. 구현은 기본 브랜치에서 읽으므로 새 필터의 전체 적용은 `main` 병합 후 확인합니다.

반복 점검은 연결된 도구와 기존 자동화로 먼저 수행합니다. Claude는 글·문서, Codex는 중요 오류·규칙·자동화 위험, CI는 코드로 판정 가능한 조건을 담당합니다. 자세한 정책은 [공용 PR 리뷰 규칙](../../.agents/rules/shared-pr-review.md)에 있습니다.

1. 승인된 `feat/*` 푸시에서 기존 `Prepare feature PR`이 이슈 쌍과 Draft PR을 준비합니다. 새 PR 본문에 자동 점검 안내도 들어갑니다.
2. Draft에서는 일반 CI를 실행합니다. 글·문서 변경이 있는 PR을 Ready로 바꾸면 Claude 콘텐츠 리뷰가 실행됩니다. 같은 PR·같은 head SHA에서 실제 리뷰 작업이 성공했다면 재실행을 생략합니다. 새 커밋은 다시 검토하고, 진행 중인 이전 리뷰는 취소합니다.
3. Codex는 이미 설정된 GitHub 자동 리뷰를 사용하고 `AGENTS.md`의 `Code Review Rules`를 따릅니다. 중복 호출 댓글을 만드는 별도 워크플로는 추가하지 않습니다. 별도 Security Review는 자동으로 활성화하지 않습니다.
4. `PR automation audit`는 PR·리뷰·기존 CI 완료 이벤트를 읽어 **Actions → PR automation audit → 해당 PR의 최신 실행 → Summary**에 보고서를 만듭니다. 제목·본문·주차 브랜치·열린 GitHub 미러 이슈의 번호, 최신 커밋의 리뷰·검사 결과를 모읍니다.

| 보고서 상태 | 의미 |
| --- | --- |
| `draft` | 아직 Draft이므로 AI 검토 완료를 요구하지 않는 단계 |
| `waiting` | 최신 커밋의 리뷰·검사가 진행 중이거나 증거가 없음·오래됨 |
| `attention` | 이슈 연결 오류, 실패한 검사, 해결되지 않은 지적 등 확인 필요 |
| `superseded` | 조회 도중 PR이 바뀌어 새 보고서가 필요함 |
| `ready-for-human-review` | 최신 커밋의 설정된 증거가 모임. 사용자 최종 검토 단계 |

보고서는 읽기 전용이며 댓글·이슈·브랜치·리뷰·병합 상태를 변경하지 않습니다. Actions 실행이 초록색이라는 것은 보고서 생성 성공을 뜻합니다. 리뷰가 없거나 오래됐거나 완료 결과 형식이 바뀌면 통과로 추측하지 않습니다. 보고서는 GitHub 미러 정보를 확인하지만 실제 Linear·Notion의 상태까지 검증하지는 않습니다.

로컬 파일 수정은 GitHub 배포가 아닙니다. 승인된 푸시와 병합 뒤 실제 CI 실행을 확인해야 하며, `issue_comment`·`workflow_run` 기반 갱신은 워크플로가 기본 브랜치에 들어간 뒤 활성화됩니다. `feat/*` → `develop` → `main` 흐름을 유지합니다. 자동 보고서는 병합 승인·실제 발행·유료 Security Review의 대체가 아닙니다.

### PR 준비 인증과 복구

`Prepare feature PR`은 먼저 기본 `GITHUB_TOKEN`의 읽기 권한으로 열린 PR을 찾습니다. 이미 있으면 같은 PR을 재사용하며 PAT·App·Linear 인증 정보를 요구하지 않습니다. 새로 만들 때만 다음 인증을 준비합니다.

- 권장 App 경로: 저장소 변수 `AUTOMATION_APP_CLIENT_ID`와 시크릿 `AUTOMATION_APP_PRIVATE_KEY`를 함께 설정합니다. App은 이 저장소에 설치하고 Contents 읽기, Issues·Pull requests 쓰기 권한을 부여합니다. 실행마다 해당 저장소에 한정한 토큰을 발급하고 작업 종료 시 폐기합니다.
- App 설정이 모두 없으면 기존 `GH_PAT`를 사용합니다. PAT도 이 저장소의 Contents 읽기, Issues·Pull requests 쓰기 권한이 필요합니다. App 설정이 일부만 있거나 App 발급·인증에 실패하면 PAT로 자동 전환하지 않습니다.
- 쓰기 전에 GitHub 저장소·이슈·PR 조회와 Linear `viewer`를 실제 API로 검증합니다. 조회 성공은 PAT의 모든 쓰기 권한을 증명하지 않으므로 권한 설정도 확인합니다. 오류 응답 본문과 비밀값은 출력하지 않습니다.
- `401`·`403`은 재시도하지 않고 갱신할 자격 증명이나 권한을 표시합니다. 읽기의 `429`·`5xx`·통신 장애만 제한적으로 재시도합니다. 결과가 불명확한 생성 요청은 자동 반복하지 않고, 같은 브랜치로 재실행해 기존 이슈·PR을 재사용합니다.
- 수동 실행의 `validate_only=true`는 이슈·PR을 변경하지 않고 인증을 검사합니다. Summary에는 준비 작업의 결과와 실패 단계를 남기며, PR 콘텐츠 검사·리뷰 결과와 구분합니다. 실패를 성공으로 바꾸거나 병합·발행을 자동 승인하지 않습니다.

헬퍼는 보호된 `develop`에서 실행합니다. 최초 도입은 기존 PR #172를 통해 `develop`에 헬퍼와 워크플로를 함께 반영한 뒤 `main`으로 전달합니다. 열린 PR 조회는 인라인 읽기 작업이라 이 도입 PR에서도 새 헬퍼 없이 재사용할 수 있습니다. 실제 토큰 교체·App 설치와 시크릿 등록은 코드 배포와 별도로 수행하고, 기본 브랜치 반영 후 검증 전용 실행으로 확인합니다.

### GitHub에서 별도로 설정할 보호 기능

같은 날 GitHub Secret scanning과 push protection도 활성화하고 API로 `enabled` 상태를 확인했습니다. 과거 경고 검토가 끝났다는 뜻은 아닙니다. 2026-12-08 재확인에서 `GH_PAT`는 401 실패 #87 이후 갱신됐고 검증 #88은 조회에 성공한 것으로 확인했습니다. 이후 #92는 인증 만료가 아니라 preflight 요청 주소의 HTTP 404로 실패했으며 주소 수정은 PR #176으로 반영됐습니다. 기존 PR을 재사용한 #93과 달리, [개선 브랜치 실행](https://github.com/codingnanyong/blog-draft/actions/runs/48065705978)은 실제 인증 사전 검사와 Linear COD-538·GitHub #178·Draft PR #179의 새 생성을 성공시켰습니다. 이는 해당 생성 경로의 검증이며 모든 토큰 권한이나 향후 유효성을 보장하지 않습니다.

2026-12-07에 [shared-protected-branches](https://github.com/codingnanyong/blog-draft/rules/28937141)를 활성화하고 두 브랜치의 적용 규칙을 API로 확인했습니다. 설정 원본은 [shared-branch-rules.json](../../.github/shared-branch-rules.json)입니다. PR 경유, force push·삭제 제한, 리뷰 스레드 해소와 최신 기준 브랜치에 대한 `validate`·`validate-flow`·`apply-metadata` 통과를 요구합니다. 검사 제공자는 GitHub Actions이며 우회 대상은 없습니다. 1인 운영의 필수 승인 인원은 0명이고 에이전트 병합에는 사용자 승인이 필요합니다. JSON 수정만으로 원격 설정은 변경되지 않습니다.

이 파일과 `CODEOWNERS`만으로 원격 보호 설정이 활성화되지는 않습니다. 다음은 저장소 관리 화면에서 확인해야 합니다.

- `main`·`develop`의 PR 필수 규칙, force push·브랜치 삭제 제한, `PR policy` 및 `Repository checks`의 `validate` 작업 필수 통과.
- Secret scanning과 push protection의 사용 가능 여부와 활성 상태. 발견된 키는 삭제에 앞서 폐기·교체.
- `.github/CODEOWNERS`에 등록된 자동화·정책 변경 검토. 1인 저장소에서는 본인 PR을 본인이 승인할 수 없으므로 리뷰 필수 인원 설정을 실제 운영 방식에 맞춤.
- GitHub App 설치·시크릿 등록 또는 저장소 범위의 만료형 `GH_PAT` 갱신. 코드 변경만으로 현재 유효하지 않은 자격 증명이 복구되지는 않음.
- Action SHA 갱신은 upstream 커밋을 확인한 별도 `feat/*` 변경으로 검토. 무인 의존성 PR 도입 전 현재 브랜치·이슈 정책과의 호환성을 먼저 확인.

후속 구조 개선은 tracker의 조회·쓰기 분리, 변경 계획 미리보기(`dry-run`), 발행 상태 전이 검증을 우선합니다. 현재 legacy `publish` helper는 부모와 Sprint를 일괄 완료하므로, 기존 발행 후속 절차의 사전 검증 없이 실행하지 않습니다.

## 글 작성 가이드

새 글은 `templates/shared-post-template.ko.md`(Velog 발행용)와 `templates/shared-post-template.en.md`(Medium 발행용)를 각각 복사해서 시작합니다. Front matter는 다음 필드를 포함합니다.

- `title`, `description`, `tags`
- `date` (YYYY-MM-DD), `status` (`draft` → 발행 후 갱신)

본문은 공유 템플릿과 `.agents/rules/shared-series-voice.md`를 기준으로 작성합니다. 표지와 제목 아래의 도입 문단으로 이전 관찰과 이번 주제를 연결하고, `01` 조우 이미지를 배치한 뒤 다음 순서로 이어갑니다.

1. **개체 정보** — 도감 번호, 게임에서 확인한 이름과 특성
2. **처음 만났을 때의 인상** — 첫인상과 관찰할 질문
3. **관찰 1, 2, …** — 필요한 만큼 질문을 나누고 사고 모형·예제·결과를 설명
4. **정리** — 이번에 확인한 핵심과 혼동하기 쉬운 차이
5. **도감 기록** — 이해의 변화와 확인된 다음 주제, 개체 등록 문장
6. **도감 등록 이미지** — 글의 마지막에 배치하고 본문 이미지의 마지막 번호 사용

참고 자료는 관련 설명 가까이에 링크하며 별도의 References 절은 필수가 아닙니다. Medium용 영문 원고에는 Markdown·HTML 테이블을 쓰지 않고 한국어 표의 항목과 의미를 보존한 목록으로 옮깁니다. 필요한 설명 이미지는 상한 없이 추가하고 본문 등장 순서대로 번호를 매깁니다. 내부 문서의 표와 실제 코드 예제는 영문 원고의 테이블 제한 대상이 아닙니다.

## 시리즈 & 제목 규칙

여러 주차에 걸친 연재는 시리즈 번호를 제목에 명시합니다. 예: `코딩 도감 #01 — 코딩 도감을 시작하며`. 하나의 `#번호`는 하나의 "챕터(주제)"를 의미하며 여러 주차에 걸쳐 이어지고, 각 주차는 `NO.001`처럼 도감 번호가 붙은 개체 하나를 관찰해 글 마지막에 등록합니다. 시리즈 운영 방식은 [로드맵 / 시리즈 계획](ROADMAP.md)을 참고하세요.

## 이미지 규칙

- 이미지는 별도로 준비한 뒤 `images/` 폴더에 함께 커밋합니다.
- PNG 형식을 기본으로 사용합니다.
- 한국어 기본 이미지와 구도를 맞춘 영어 현지화 이미지는 같은 `images/` 폴더에 두고, 영어 파일명에 `.en.png` 접미사를 붙입니다.
- 각 이미지 삽입 전에는 문맥을 잇는 짧은 도입 문장을 작성합니다.
- 파일이 손상되지 않았는지(PNG 시그니처 등) 커밋 후 반드시 확인합니다.
