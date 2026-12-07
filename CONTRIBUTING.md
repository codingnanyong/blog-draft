# Contributing

## 한국어

이 저장소는 codingnanyong 1인이 작성·검토하는 블로그 초안 저장소로, 외부 Pull Request는 받지 않습니다. 다만 오탈자, 깨진 링크, 기술적 오류를 발견하셨다면 Issue로 알려주시면 감사하겠습니다.

### 내부 작업 절차

`develop`으로 가는 모든 PR은 Linear·GitHub 미러 이슈 한 쌍을 요구합니다 (CI가 강제):

1. 주간 작업은 Linear의 기존 반복 이슈를 찾아 사용하고 `feat/cod-<n>-<slug>` 브랜치에서 작업합니다. 주차와 독립적인 유지보수는 `feat/<slug>`를 사용합니다.
2. 로컬 검증 후 사용자의 명시적 승인을 받아 푸시합니다. `Prepare feature PR`이 Linear 이슈와 GitHub 미러 이슈를 재사용하거나 만들고 Draft PR을 준비하므로 중복 이슈를 먼저 만들지 않습니다.
3. PR 제목은 `COD-<n>`으로 시작하고 본문에는 `Closes COD-<n>`과 `Closes #<n>`을 포함합니다.
4. `main`은 `develop`에서만 갱신합니다. 병합과 실제 블로그 발행은 각각 사용자가 결정합니다.

자세한 내용은 [.agents/rules/shared-git-pr-policy.md](.agents/rules/shared-git-pr-policy.md) 참고.

필수 도구와 로컬 검증 명령은 [저장소 구조 & 작성 가이드](docs/kor/PROJECT_STRUCTURE.md#로컬-검증), 보안 제보는 [SECURITY.md](SECURITY.md)를 참고하세요.

## English

This repository is a personal blog draft workspace written and reviewed solely by codingnanyong; external pull requests are not accepted. That said, if you spot a typo, a broken link, or a technical inaccuracy, please open an Issue — it's genuinely welcome.

### Internal workflow

Every PR into `develop` requires a mirrored Linear/GitHub issue pair (CI-enforced):

1. Reuse the existing recurring Linear issue for weekly work and use `feat/cod-<n>-<slug>`. Independent maintenance uses `feat/<slug>`.
2. Run local checks, then push only with the user's explicit go-ahead. `Prepare feature PR` reuses or creates the Linear/GitHub issue pair and prepares a Draft PR; do not create duplicate issues beforehand.
3. Start the PR title with `COD-<n>` and include `Closes COD-<n>` and `Closes #<n>` in its body.
4. Update `main` only through `develop`. The user decides merging and actual blog publication separately.

See [.agents/rules/shared-git-pr-policy.md](.agents/rules/shared-git-pr-policy.md) for details.

See [local validation](docs/eng/PROJECT_STRUCTURE.md#local-validation) for prerequisites and commands, and [SECURITY.md](SECURITY.md) for private reporting.
