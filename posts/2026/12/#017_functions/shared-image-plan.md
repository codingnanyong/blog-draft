# NO.017 image plan

Built-in imagegen. Korean master images first; English is a text-only localization
of each accepted Korean asset. Preserve layout, characters, palette and whitespace.
Body images follow reading order; registration is generated last in each language.

Shared prompt: sparse retro 16-bit pixel art, warm cream field, thick near-black
outlines, burnt orange and restrained brown. Match the approved role references.
Explorer: orange cap and jacket, black hair, backpack, field guide. Specimen:
`references/codigdex-monsters/ch04.javascript/callback-fox-lv2.png`; preserve upright
ears, cream muzzle/chest, luminous antennae, pale wings, dark limbs, and glowing
brace-shaped tail. No extra scenery, pseudo-code, logos or unlisted readable copy.

## thumbnail.v2.png / thumbnail.en.png

Wide landscape near 1.91:1. Large double-border title on left; explorer and fox
on right with a simple repeated-input/same-rule motif. Match NO.016 thumbnail.

- KO: `코딩 도감 #04`; `JavaScript · 두 번째 관찰`; `함수, 동작에 이름을 붙이다`
- EN: `Codigdex #04`; `JavaScript · Observation 2`; `Functions: Naming Behavior`

## 01-callback-fox-encounter.png / .en.png

Square sparse RPG encounter. Name, Lv.2 and exactly one HP bar at upper left;
fox upper right, explorer lower left; one bottom double-border dialogue panel.
Reference: NO.001 encounter v2, with NO.017 identity.

- KO: `콜백 여우`; `Lv.2`; `HP:`; `야생의 콜백 여우가 나타났다!`
- EN: `Callback Fox`; `Lv.2`; `HP:`; `A wild Callback Fox appeared!`

## 02-define-and-call.png / 02-define-and-call.en.v2.png

Square teaching card. Thin double-border title, two wide stacked rows, short bottom
caption. Small explorer and fox; large readable code. No battle UI.
Reference: NO.001 first-concept v2, retaining sparse current-series style.

- KO title: `정의와 호출`
- KO column labels: `정의`; `호출`
- Code left: `function makeEncounterNote(name) {`; `  return "Encounter: " + name;`; `}`
- Code right: `makeEncounterNote("Callback Fox")`
- KO short labels: `동작 준비`; `본문 실행`
- KO caption: `정의한 동작은 호출할 때 실행된다`
- EN replacements: `Define and Call`; `Definition`; `Call`; `Prepare behavior`;
  `Run the body`; `Calling runs the defined behavior`
- Code stays identical in English.
- English v2 reduces only the oversized left-hand `Call` word to match the
  letter height of `Definition`. Preserve both label borders and every other
  text/code region, character and layout pixel; retain the original English PNG.

## 03-input-and-return.v2.png / 03-input-and-return.en.png

Square process card. Framed title, dominant vertical three-stage flow and one
bottom caption. Show paired inputs entering the function and one returned value
reaching nextCount. Small explorer follows arrows. No reassignment of currentCount.
Reference: NO.001 process v2, adapted to a clean vertical flow.

- KO: `입력에서 반환까지`; `매개변수`; `count = 2`; `amount = 3`;
  `addEncounters`; `return count + amount;`; `반환값`; `nextCount = 5`;
  `반환값을 호출한 곳에서 사용한다`
- EN replacements: `From Input to Return`; `Parameters`; same code;
  `Return value`; same code; `Use the return value at the call site`

## 04-output-vs-return.v2.png / 04-output-vs-return.en.v2.png

Square explanatory comparison card for Observation 3, immediately after the
developer-tools evaluation-result paragraph and before the section separator.
Match 02's framed title, two wide stacked comparison rows, and short caption.
Keep the explorer and Callback Fox small; no battle UI. Each row follows its
function name to code to the caller's resulting value, with a short speech bubble.
Wrap panels within each row when needed to keep every code string readable.

- KO title: `출력과 반환`
- Row 1 label: `printEncounter`
- Row 1 code: `console.log("Encounter: " + name);`
- Row 1 result: `printed = undefined`
- Row 1 bubble: `화면에 출력`
- Row 2 label: `makeEncounterNote`
- Row 2 code: `return "Encounter: " + name;`
- Row 2 result: `note = "Encounter: Callback Fox"`
- Row 2 bubble: `값을 돌려줌`
- KO caption: `출력은 보여 주고, 반환은 돌려준다`
- EN replacements: `Output vs. Return`; `Shows on screen`; `Returns a value`;
  `Output shows a value; return hands it back`
- Keep all function names, code and results identical in English. No other
  readable text. English is a text-only edit of the accepted Korean asset.
- User-requested v2: edit only the fox in the original Korean 04 to match the
  approved blog appearance in 02 and 05: forehead diamond, large patterned wings,
  patterned limbs, and a glowing `3`-shaped tail with a diamond. Keep the fox small
  within its existing area. Preserve the explorer, every text/code/result string,
  arrows, borders, spacing and palette. Localize that accepted Korean v2 to
  English with the four replacements above; keep speech-bubble borders fixed.
  Save both as new v2 siblings and retain the original pair.

## 05-callback-flow.png / .en.png

Square explanatory flow card. Framed title; top function-value card passed to
formatter; below it one clear vertical execution path with exactly four stages:
Start output, formatter(name) invocation, note output, End output. No timers,
clocks, waiting, asynchronous labels or battle UI. Small explorer/fox in margin.

- KO: `함수를 전달하고 호출한다`; `함수 값 전달`;
  `makeEncounterNote`; `formatter`; `Start`;
  `formatter(name)`; `Encounter: Callback Fox`; `End`;
  `이 콜백은 호출 중에 동기적으로 실행된다`
- EN replacements: `Pass a Function, Then Call It`; `Pass function value`;
  same code/output labels; `This callback runs synchronously during the call`

## 06-callback-fox-registration.png / .en.png

The existing accepted card is reused unchanged and renamed to 06 at the user's
request; no regeneration is needed for this revision. Square registration card,
thick black/orange frame, black header, specimen window left, metadata right,
approval stamp, exactly five slots with only first two orange, full-width black
footer. Blank cream portrait contains fox alone: no explorer, ground, shadow,
props or scenery. Reference: NO.016 registration, with identity and 2/5 updated.

- KO: `코딩 도감 등록`; `NO.017`; `콜백 여우`; `분류`;
  `JavaScript 학습형`; `특성`; `입력을 받아 재사용 가능한 동작을 수행한다`;
  `등록 완료`; `2/5`; `NO.017 등록 완료`
- EN replacements: `Codigdex Registration`; `NO.017`; `Callback Fox`; `Type`;
  `JavaScript learning type`; `Trait`; `Performs reusable behavior from inputs`;
  `Registered`; `2/5`; `NO.017 Registered`

## Review corrections

- Thumbnail v2 uses the established blog appearance: forehead diamond,
  patterned wings/limbs and diamond-bearing tail. This is the appearance the
  user explicitly selected for 04 v2 too; it is not a claim of game-asset fidelity.
  Preserve all title text, layout, explorer and input cards.
- Process v2 changes only `인수` to `매개변수`, so `count = 2` and `amount = 3`
  identify parameter bindings. Preserve all other pixels and code.
- Keep both original PNGs as versioned predecessors; manuscripts use v2.
- Observation 3 now gets the output-versus-return comparison above. Existing
  callback and registration PNGs are renamed from 04/05 to 05/06 without any
  content change; verify their SHA-256 hashes before and after renaming.
- English 04 preserves the Korean speech-bubble borders; wrap `Shows on screen`
  and `Returns a value` over two lines rather than widening their panels.
  The English footer has no terminal period, matching the requested text.
- For this addition, the actual local game's resolved asset is
  `packages/game-assets/files/monsters/ch04.javascript/callback-fox-lv2.png`,
  SHA-256 `5ba9f6ca365cb3679a09682c8d814d5091ff0b4bf0245c77f18085db0d6fa781`.
  It differs from the older blog reference (SHA-256
  `cd3a6ac5f467c90ba8d1087f24894c37a8ca14320d981eb4ff60bdf3307847f8`).
  The original 04 used that inspected game asset. The user's later explicit
  instruction selects the existing blog 02/05 appearance for 04 v2 instead, so
  the accepted images use one consistent blog appearance. Preserve the original
  04 pair as versioned predecessors and keep the provenance distinction explicit.

## Accepted deliverables and validation

- Built-in imagegen produced seven accepted images per language; each English
  image was localized from its accepted Korean counterpart. No CLI fallback.
- All fourteen active files are saved in this post's `images/` directory. Original
  Korean thumbnail/process, English 02, and both 04 versions remain alongside
  their v2 replacements.
- Inspected exact text, specimen identity, Lv.2, five progress slots with two
  filled, matching language layouts, and final registration placement.
- Verified all Markdown references, reading-order numbers, PNG signatures and
  dimensions; the draft passed the nine-item mechanical checklist.
- After this revision, all nine checklist items passed again with seven images
  per language, body images 01-06, and registration last. Repository checks and
  `git diff --check` passed. Node.js confirmed Observation 3's console output,
  `printed === undefined`, and `note === "Encounter: Callback Fox"`.
- Every pre-existing PNG remains byte-identical to the revision's starting
  snapshot, including the four renamed files. Original manuscript text and code
  are unchanged apart from the requested image insertion and image-path updates.
- The later user-requested 04 v2 pair was made with built-in imagegen: Korean
  fox-only edit against 02/05, followed by English text-only localization of that
  accepted Korean v2. Inspected forehead diamond, patterned wings/limbs and
  diamond-bearing tail in both languages; code/results, explorer and comparison
  layout are preserved. Both manuscripts now reference the v2 siblings, with
  their existing alt text unchanged and the original PNG pair retained.
