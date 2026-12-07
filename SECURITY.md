# Security Policy

## 한국어

이 저장소는 블로그 콘텐츠와 이를 관리하는 Python·셸 스크립트, 에이전트 훅, GitHub Actions를 포함합니다. 실행 코드와 외부 서비스 인증 정보도 보안 검토 대상입니다. 민감 정보 노출이나 자동화 취약점을 발견하면 공개 Issue 대신 <codingnanyong@gmail.com>으로 비공개 제보해 주세요. 실제 키 값이나 개인정보를 공개 게시물에 붙이지 마세요.

- 실제 인증 정보는 로컬 `.env` 또는 GitHub Actions secrets에만 보관합니다. `.env.example`에는 자리표시자만 둡니다.
- 로컬 Git 훅은 Python 3.11+가 없거나 Git 검사에 실패하면 작업을 차단합니다. 도구 훅의 실행에는 각 에이전트의 훅 신뢰 설정이 필요합니다.
- `Repository checks`는 인증 정보 없이 비밀값 패턴, 글 메타데이터, 한·영 파일 쌍, 이미지 참조와 PNG 시그니처를 검사합니다. 현재 텍스트 대상 검사이며 과거 커밋·모든 종류의 비밀값을 보증하지 않습니다.
- CI는 Action 커밋 SHA를 고정하고 checkout 인증 정보 저장을 끄며, 비밀값과 쓰기 권한을 필요한 단계·작업으로 제한합니다.
- 노출된 키는 파일을 지우는 것만으로 해결되지 않습니다. 먼저 해당 서비스에서 폐기·교체하고, 영향 범위와 과거 커밋을 확인합니다. 이력 재작성과 강제 푸시는 사용자가 결정합니다.

구조, 검증 명령, GitHub에서 별도로 설정해야 할 보호 기능은 [저장소 구조와 검증](docs/kor/PROJECT_STRUCTURE.md)을 참고하세요.

## English

This repository contains blog content plus Python and shell automation, agent hooks, and GitHub Actions. Executable code and service credentials are part of its security surface. Report exposed secrets or automation vulnerabilities privately to <codingnanyong@gmail.com>. Do not post actual credentials or personal data in public issues.

- Store real credentials in a local `.env` or GitHub Actions secrets. `.env.example` contains placeholders only.
- Local Git hooks fail when Python 3.11+ is unavailable or Git inspection fails. Agent tool hooks require the host's hook trust review before execution.
- `Repository checks` runs without credentials and checks secret patterns, post metadata, language pairs, image references, and PNG signatures. It checks current text; it does not guarantee coverage of historical commits or every secret format.
- CI pins Action commit SHAs, disables persisted checkout credentials, and scopes secrets and write permissions to the steps and jobs that need them.
- Revoke and replace an exposed credential before removing the file. Assess service access and repository history. History rewrites and force pushes remain the user's decision.

See [repository structure and validation](docs/eng/PROJECT_STRUCTURE.md) for local checks and the GitHub protections that require separate configuration.
