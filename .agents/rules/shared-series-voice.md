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

## Natural prose

The user wants posts that do not read as AI-written. `posts/2026/09/#001_git/index.ko.md` is the voice reference: it says what was confusing, what turned out to be true, and what is still unclear, in short plain sentences. Later posts drifted into a manual's voice, so do not copy their phrasing. Take only structure from the most recent post.

- **Say it once, directly.** State what happens. Use "A가 아니라 B" / "not A but B" and "~는 것은 아니다" only when readers really hold the wrong idea, and then name that idea. Do not add a denial just to be safe.
- **Name the action.** Avoid stock study verbs that say nothing concrete: `구분한다`, `나누어 본다`, `살핀다`, `살펴본다`, `읽어 본다`, `확인한다` as a paragraph's closing line. Write what to press, change, or look for, or stop at the fact.
- **No lesson at the end of every paragraph.** If the last sentence restates the paragraph or turns it into a maxim, delete it.
- **Bold only new terms** at first mention and the rare line a reader must not miss. Do not bold a paragraph's conclusion for emphasis.
- **Vary the openings.** Do not start section after section with `이번에는`, `오늘은`, `지난주에는` / "This time", "Today", "Last week". Skip lines that announce what the text is about to do.
- **Ask few questions.** One real question in the introduction is enough. Do not line up three, and answer every question that is asked.
- **Let the rhythm be uneven.** Mix short and long sentences. Do not force lists, comparisons, or examples into threes or matching pairs.
- **Cut side notes.** Drop caveats and edge cases the reader does not need for this week's example. Keep a caveat when leaving it out would make the text wrong.
- **Summary and closing add something.** The summary holds only what is worth remembering, not one bullet per section. The Codigdex note says what changed in understanding or is still unclear, not the summary again.
- **Real experience only.** Past-tense, first-person lines are what make #001 sound human, but they must come from the user. Ask for one or two real moments (what confused them, where they hit it at work). If there are none, write plainly; never invent a memory, mistake, or feeling, and never add typos or slang to look human.
- **English follows the same rules.** Localize the meaning, not the Korean sentence shape. Also avoid "not just X, but Y", "X matters", stacked dashes, and "I will examine / separate / follow".

Fixed series parts (specimen info, registration line, dex vocabulary) keep their set wording. Naturalness never outranks technical accuracy.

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
