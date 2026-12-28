---
name: shared-weekly-images
description: Produce a week's series images per language (thumbnail, encounter, concept, process and registration card, plus explanatory images when they aid readability, numbered in reading order) in the established pixel-art style, Korean first then English localization. Use when a weekly post needs its images generated, replaced, or localized.
---

# Weekly images

The visual rules, canonical references, and role templates are in `.agents/rules/shared-images.md`. Role layouts do not reserve filename numbers; body filenames follow the article's reading order.

1. **Read the drafts.** Read both `index.ko.md` and `index.en.md` and identify the exact paragraph each image supports.
2. **Confirm the numbers.** Get the specimen number (`NO.00x`), `Lv.<week>`, current/total chapter count (progress slots), and next topic from the roadmap.
3. **Plan all images** (thumbnail, the four role images, and any explanatory images) before generating the first one, and number the body images `01`, `02`, … in reading order; the registration card takes the last number. Add an explanatory image wherever a step, comparison, or pitfall in the prose reads more easily as a picture; readability outranks keeping the count low. Read `.agents/rules/shared-image-composition-plans.md`, preserve its role layouts, and list every visible string verbatim.
   - Keep this working plan in context, or in ignored `.codex-tmp/` if a temporary file is needed. Do not add `shared-image-plan.md`, prompts or generation/review logs to the post folder, commit or Drive backup unless the user asks for them. Final post deliverables are the two manuscripts and accepted images.
4. **Look at the references.** Open the canonical approved images for each role; a prose description is not enough. Pass them to the image tool as strict references: their layout, whitespace, pixel density, characters, palette, typography, and UI structure are templates to preserve.
   - Codex: use the `imagegen` skill and `view_image`.
   - Always include an original approved Git-chapter image of the same role as the pixel-style anchor. Label its role separately from a recent layout reference and the actual game character asset. Do not generate from the latest post alone; successive references must not make sprites smoother each week.
   - Specify visible pixel clusters, stepped contours, discrete shading tones, and an intended logical pixel scale. Reject vector-like rounded art, antialiasing, and gradients; a pixel border or grain filter is not a substitute for sprite construction.
5. **Generate the Korean images,** one asset per call. Generate as many concept, process, and explanatory images as the article needs, with no upper limit; create the registration card only after those images are complete. Give it the final body-image number, never a fixed `04`. Never batch different roles into one prompt.
6. **Inspect each Korean image.** Check the Hangul, specimen number, `Lv`, chapter fraction, progress slots, branch labels, and completion text. Compare character pixel density and shading with the original style anchor at equal displayed and normal blog widths. Reject smooth illustration even when its text and composition pass. If correcting reported style drift, review one Korean preview before changing the rest of the weekly images or manuscript links. Reject and regenerate on any miss.
7. **Localize to English.** Make the English version as a text-localization edit of the accepted Korean image: change only the listed text and keep every other pixel. Follow the same reading order, localize the registration card last, and keep the Korean numbering. Save it as `<name>.en.png` and inspect it again.
8. **Save the accepted images** into the post's `images/`. Never overwrite an existing file; use `.v2.png` instead.
9. **Update both Markdown files** with the image paths and meaningful alt text.
10. **Verify:** each language has one thumbnail and the same body images numbered `01`, `02`, … in reading order with no gaps, the registration card has the last number and comes last, and every reference resolves to a file. Let the `claude-post-checker` agent confirm when working in Claude Code; Codex may run the same checklist directly.
