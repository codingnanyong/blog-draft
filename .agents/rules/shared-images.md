---
paths:
  - "posts/**/images/**"
  - "references/**"
---

# Series image rules

The step-by-step generation procedure is the `shared-weekly-images` skill. This file holds the rules every image must meet. The durable role-by-role layout decisions and current specimen registry are in `shared-image-composition-plans.md`.

## Visual identity

- Preserve the established sparse retro 16-bit pixel-art identity: warm cream background, generous negative space, thick near-black pixel outlines, burnt Git-orange accents, restrained brown details, and simple black-and-cream RPG interface panels.
- Preserve the recurring explorer: orange cap, orange jacket, backpack, black hair, usually seen from behind or in profile while holding a field guide.
- Preserve the recurring Git specimen language: a simple friendly burnt-orange creature with white eyes and branch-node antennae. Adapt its silhouette to the week's concept without replacing it with a different art direction. `references/codigdex-monsters/` is character reference only, not a layout template.
- Keep subjects simple and readable at blog width. Match the relatively flat, clean compositions of the approved references.
- Avoid photorealism, glossy 3D, neon colors, gradients, dramatic lighting, painterly rendering, dense textures, oversized monsters, detailed rooms, bookshelves, crowded desks, elaborate landscapes, and unnecessary props.
- Never add corporate logos, watermarks, decorative pseudo-code, or tiny unreadable interface copy.

## Pixel-art acceptance and style drift

- Keep an original approved Git-chapter image for the same visual role as the pixel-style anchor in every generation. Later approved images can supply layout or localization references, but never replace that original anchor by themselves. Label style, layout, and game-character references separately in the prompt.
- Require visible square pixel clusters, consistent stepped silhouettes, flat color regions, and a small set of discrete shading tones. State the intended logical pixel scale in the prompt (for example, a roughly 256px square scene enlarged with nearest-neighbor appearance); a high-resolution output canvas is not permission to draw finer, smoother characters.
- Reject smooth vector-like curves, fine rounded outlines, antialiased character edges, blended shading, gradients, and glossy lighting even when the palette and RPG panels match. Adding grain, a pixelated frame, or a pixel font does not make smooth character art acceptable.
- Compare the original anchor and candidate at the same displayed width, including normal blog width. Inspect the cap, face, hands, backpack, specimen silhouette, and shading clusters separately from text accuracy and layout. Keep Korean and English labels readable rather than forcing small glyphs onto the character's coarse grid.
- When the user reports style drift, inspect one Korean comparison preview before propagating the treatment across the weekly set. This is a visual checkpoint, not completion of the full request or an automatic requirement to ask permission again. If the preview is explicitly awaiting user review, preserve existing links until that review. Keep unaccepted previews in ignored `.codex-tmp/` or the image tool's preview location.
- A request to improve a week's images covers every active thumbnail and body image in both manuscripts unless the user limits it. Track every role/language pair through generation, visual review and link updates; never report the set complete after improving only a sample.
- A correction changes only the requested properties. Preserve settled copy, code, diagram meaning, panel layout, character proportions and fixed equipment unless those are part of the requested correction. English localization must preserve the Korean master's rendering and composition; inspect every pair for unintended changes.
- Coarsening pixel texture must preserve the game character's small identifying features. Check visible eyes, nose, mouth, antennae, markings, tail tip and fixed equipment against the actual game asset at native resolution, enlarging details when needed. Check blog/mobile readability separately. Reduced previews, matching language pairs and a correct silhouette cannot establish that small details are intact; record both review results for every saved file before declaring it problem-free.

## Canonical references (Git chapter)

When a later image is explicitly approved by the user, it becomes an additional reference for the same visual role, regardless of its filename number.

- Thumbnail: the most recently approved `thumbnail*.png` plus `posts/2026/09/#001_git/images/thumbnail.v2.png`.
- `01`: `posts/2026/09/#001_git/images/01-git-encounter.v2.png`, `posts/2026/09/#002_branch-merge/images/01-branch-merge-encounter.png`.
- `02`: `posts/2026/09/#001_git/images/02-git-three-areas.v2.png`, `posts/2026/09/#002_branch-merge/images/02-branch-parallel-worlds.png`.
- `03`: `posts/2026/09/#001_git/images/03-git-basic-flow.v2.png`, `posts/2026/09/#002_branch-merge/images/03-merge-timelines.png`.
- Registration card: `posts/2026/09/#001_git/images/04-git-sprout-registration.v2.png`, `posts/2026/09/#002_branch-merge/images/04-branch-twins-registration.v2.png`.

## Visual role templates

- `thumbnail`: wide landscape near `1.91:1`. A large readable series/topic title and one clear scene, with safe margins for Velog and Medium cards. It may be more detailed than body images but uses the same characters and palette.
- `01 — encounter`: square `1:1`, intentionally sparse classic RPG battle screen. Specimen name, `Lv.<week>`, and one HP bar at the upper left; explorer at the lower left; one or two simple topic specimens at the upper right; one large double-border dialogue box across the bottom. No scenery, infographic, command menu, desk, or extra panels.
- `02 — first concept`: square `1:1` teaching card. One thin double-border title panel at the top, a simple two- or three-part comparison in the center, one short caption panel at the bottom. Large icons, a small explorer/specimen pair, generous cream space.
- `03 — second concept or process`: square `1:1` timeline or flow scene. One framed title at the top, one large central timeline/process diagram with the explorer participating, one short takeaway panel at the bottom. Instructional, not another battle screen.
- `registration card` (always the last number): square `1:1`; ends every weekly post. Thick black/orange outer frame, black `코딩 도감 등록` header (or its English localization), specimen window on the left, number/name plus type and trait panels on the right, an approval stamp, a progress bar with exactly the current number of chapter slots filled, and a full-width black bottom panel declaring that week's registration complete (the whole chapter on the final week). The specimen window is a clean portrait: only the registered specimen or specimen group, centered on a blank warm-cream field, with no explorer, props, ground, grass, rocks, scenery, or cast shadow. Every `NO.00x` is an individual registered specimen; never label it an observation log. Next-topic previews belong in the prose before this image.
- `explanatory`: optional and unlimited, added wherever a picture makes the prose easier to follow (a step sequence, a before/after, a common pitfall). Square `1:1`, built like `02` or `03`: one framed title, one comparison or flow using the post's own example names and commands, one short takeaway panel. Number them in reading order with the other body images; they sit before the registration card, which takes the last number. Use the series' own terms exactly (e.g. 셸, never 셀).

## Game character verification

- Before generating a specimen, resolve its actual `assetKey` in the current game source and inspect that asset. Compare it against the blog reference; a copied reference is not proof of game fidelity.
- NO.012 audit (2026-11-14): the local game asset `packages/game-assets/files/monsters/ch03.html-css/style-shell-lv2.png` differs from `references/codigdex-monsters/ch03.html-css/style-shell-lv2.png`. The game asset has a small pale triangular trowel, an uncovered head, and no mallet, helmet, blueprint, swatch chart, or large square buckle. Use the byte-identical `references/codigdex-monsters/ch03.html-css/shared-style-shell-lv2.game.png` snapshot (SHA-256 `17ae044c5cccf51528c69e003d5a5a6041952fc702dcc66f45dcf58e7cfd3c0a`). The older unprefixed reference and mallet correction are divergent; never treat them as canonical. Game classification is `HTML/CSS 학습형` / `HTML/CSS learning type`, trait is the four-layer calculation from `careerMonsterQuizzes.ts`.
- NO.011 audit (2026-11-14): use `references/codigdex-monsters/ch03.html-css/shared-structure-sprout-lv1.game.png`, byte-identical to the game asset (SHA-256 `c2f7e9d0c4218d0528064bc7343d234f49691cb126b9fd11ca2825c65c369ffb`). Structure Sprout has an orange bare chest/neck, a small brick shell with crenellated top, and a small pale triangular trowel. Do not add the older reference's cream collar or shield-shaped chest bib; do not strip the actual trowel from registration. Type is `HTML/CSS 학습형` / `HTML/CSS learning type`; trait is using HTML elements matching content meaning.
- Preserve game identity and fixed equipment across roles, including registration. Exclude unrelated scene props from registration portraits.
- Resolve the actual game assetKey and inspect that asset before generation; compare the prepared character set too. Preserve fixed character gear in every role, including registration.
- NO.013 (2026-11-23): verified game asset `monsters/ch03.html-css/cascade-weaver-lv3.png`, snapshot `references/codigdex-monsters/ch03.html-css/shared-cascade-weaver-lv3.game.png` (SHA-256 `dcaa5a34da910f05dcd4a3c923ada84a9429722c5ebcc01ab008a272b859f2fe`). Keep staff, orange/cream cape, layered shell and blue/orange magical ribbons in every role including registration. No helmet, mallet, trowel or blueprint. NO.013: Korean is `캐스케이드 위버`, English `Cascade Weaver`, Lv.3, chapter 3/5.
- NO.015 (2026-12-07): verified `careerRegionMonsters.ts`, `careerMonsterNames.ts` and `careerMonsterQuizzes.ts` against game asset `monsters/ch03.html-css/responsive-layout-paladin-lv5.png`. Use the byte-identical `references/codigdex-monsters/ch03.html-css/shared-responsive-layout-paladin-lv5.game.png` snapshot (SHA-256 `c701a7510af13b51974d9ba678c101550edc74e5838acafbb93042ea3fa93dba`); the older unprefixed reference differs. Preserve orange body, upright ears, jeweled headband, staff with pale/orange diamond tip and cream ribbon, layered orange/cream shell and shield. Do not copy Lv.4's blue cape/ribbons. Name: `반응형 레이아웃 성기사` / `Responsive Layout Paladin`, Lv.5, HTML/CSS learning type. Concept: accessibility; use the game's keyboard/assistive-technology trait. Registration has all five slots filled and an HTML/CSS chapter-complete footer, even while the article remains a draft.

## Text and localization

- The Korean asset comes first. The English asset is a text-localization edit of the accepted Korean image that changes only the requested text and preserves every other design decision.
- List every visible string verbatim in the prompt and require no other readable text. Keep captions to one short sentence or phrase.
- Cross-check every selector/value label in explanatory images against the runnable example, not just the final color. For NO.013, `#245a81` belongs to `.highlight`; `.note` declares `#6a4a2c`.
- Reject and regenerate when text is misspelled, Hangul is malformed, the English composition drifts from Korean, the wrong number of progress slots is filled, or the visual role template is not followed.
