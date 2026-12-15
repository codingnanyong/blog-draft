---
paths:
  - "posts/**"
  - "templates/**"
  - "docs/**/ROADMAP.md"
---

# Codigdex series voice

## Voice

- Treat development concepts, tools, errors, and debugging experiences as specimens that are discovered, observed, and recorded.
- Use an approachable first-person learning-log voice rather than textbook prose.
- Explain the mental model before listing commands.
- Keep headings, specimen information, observations, summary, and the closing Codigdex note consistent with nearby posts.
- Use the shared post templates for the current structure: a cover and unheaded introduction with the encounter image, specimen info, first impression, as many observations as needed, summary, then the Codigdex note and final registration image. Link sources next to the relevant explanation; a separate References section is optional.
- Preserve continuity with the previous observation. Preview the next one only when the roadmap or the user confirms it.

## Naming and numbering

- Korean uses `코딩 도감`; English uses `Codigdex` — a localized coinage, never the transliteration "Coding Dogam" or "Coding Encyclopedia". The name was deliberated twice; do not propose a rename unless a concrete collision surfaces.
- A `#NN` series is a **chapter**; each week registers one **specimen** `NO.00x`.
- Write dex numbers uppercase as `NO.001` in Markdown. `No.001` renders oddly on Velog/Medium (enforced by a hook). Text baked into images may still read `No. 004`.
- Chapters and dex numbers follow the user's game repo (`github.com/codingnanyong/codigdex`, under `packages/game-content/src/domain/`): Git and Linux in `chapters/*.ts`, `CH.03`–`CH.22` in `careerRegionMonsters.ts`, `CH.23`–`CH.27` in `promotionChapters.ts` and `additionalPromotionChapters.ts`, expeditions in `openSourceChapters.ts`. The next chapter holds the number after the last registered one, and blog `#NN` matches game `CH.NN`. Git = NO.001–005, Linux = NO.006–010, HTML/CSS = NO.011–015. Re-read the game repo before numbering later chapters, because unreleased chapters' numbers shift.
- `## 개체 정보` / `## Specimen info` opens with two bullets: `- 도감 번호: NO.00N` / `- Dex number: NO.00N` (the number only), then `- 이름: <캐릭터 이름>` / `- Name: <English character name>`, the specimen's name from the game repo (e.g. 깃새싹 / Git Sprout). The name is never the topic or command list; the title and body carry the topic. A chapter's final week registers its last specimen and frames it as completing the chapter.

## English localization

- Write `index.en.md` as a natural localization that preserves the Korean article's meaning, structure, code, and image sequence.
- Reuse the established vocabulary from `docs/eng/ROADMAP.md`: specimen (개체), encounter (조우/만남), observation (관찰), and "dex" as the common noun.
- Localize other coined Korean terms into natural English coinages rather than transliterations.
- English manuscripts target Medium and must use a table-free layout. Do not use Markdown tables or HTML tables in `index.en.md` or the English post template. Rewrite Korean tables as bulleted lists (for example, `` - `Tab`: move to the next focusable element. ``), preserving every item and its meaning. The Korean manuscript may keep tables for Velog. This restriction applies to publication manuscripts, not internal roadmap tables or literal code examples.
