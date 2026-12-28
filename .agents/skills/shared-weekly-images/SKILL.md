---
name: shared-weekly-images
description: Produce a week's series images per language (thumbnail, encounter, concept, process and registration card, plus explanatory images when they aid readability, numbered in reading order) in the established pixel-art style, Korean first then English localization. Use when a weekly post needs its images generated, replaced, or localized.
---

# Weekly images

Read `.agents/rules/shared-authority.md`, `.agents/rules/shared-images.md`, and
`.agents/rules/shared-image-composition-plans.md` before starting. Those files own
the visual rules, fixed reference paths, role layouts, and specimen facts.
Role layouts do not reserve filename numbers; body filenames follow reading order.

## Establish the scope and fixed references

1. **Inventory both drafts.** Read `index.ko.md` and `index.en.md`; record every
   active image's role, supported paragraph, language, current path, proposed new
   path, and review state. For a whole-week improvement, include the thumbnail and
   every body image in both languages unless the user explicitly narrows the scope.
   A single comparison preview is not completion of that request.
2. **Confirm content.** Resolve `NO.00x`, `Lv.<week>`, chapter progress, and next
   topic from the roadmap and current game source. Inspect the actual game asset
   resolved through `assetKey`; a similar blog reference is not proof of identity.
   Record a feature checklist from that asset: visible eyes, nose, mouth, antennae,
   markings, tail tip, fixed gear and counts of repeated details. List only features
   actually present and visible in the pose; do not invent anatomy. Include this
   checklist in correction prompts so coarser pixels cannot erase small features.
3. **Freeze the design contract before generation.** Open and label the inputs
   separately, then keep these choices for every image in the set:

   | Input | Authority | Must not supply |
   | --- | --- | --- |
   | Original Git image for the same role | Pixel density, stepped contours, palette and sparse visual grammar | Another week's specimen identity |
   | Current role layout and exact draft copy | Panel positions, relative character sizes, diagram, text and whitespace | Permission to smooth the sprites |
   | Actual game sprite | Silhouette, colors, fixed equipment and distinguishing features | Replacement of the blog's layout or pixel scale |

   Use the registry's NO.018 corrected set as an additional coarse-pixel comparison
   where useful. Never replace the original anchor with the latest generated image
   alone, or silently promote a new generation to the style standard. For an extra
   explanatory image, select the Git comparison or process role that fits its layout.
4. **Plan every image and visible string.** Include the thumbnail, encounter,
   concept, process, registration, and as many explanatory images as aid the prose.
   Number body images in reading order, with registration last. For a correction,
   list requested changes and preserve all other decisions: copy, code, diagram
   meaning, layout, character proportions and fixed equipment. Keep the inventory,
   prompts and review notes in context or ignored `.codex-tmp/`, never in the post
   deliverables or commit unless the user asks.

## Generate and inspect Korean first

5. **Use the image workflow.** Codex reads the `imagegen` skill and inspects local
   references with `view_image`. Pass the separately labeled inputs to the tool.
   Generate one asset per call, never several roles in one prompt. Complete all
   concept, process and explanatory images before generating registration.
6. **State the rendering constraints in every prompt.** Require visible square
   pixel clusters, stepped silhouettes, thick near-black outlines, flat colors and
   roughly two or three discrete shading tones per material. For a square scene,
   aim for the appearance of a roughly 256px logical scene enlarged without
   smoothing; compare the actual output rather than trusting this instruction.
   Keep text and code readable independently of the coarser sprite grid. Reject
   smooth vector curves, fine antialiased character edges, gradients, glossy
   highlights, and grain or pixel borders used to disguise smooth illustration.
7. **Inspect every Korean candidate visually.** Open the actual saved file at
   native resolution (100%), then inspect enlarged face and equipment details if
   necessary. Check each feature against the game asset and feature checklist;
   compare the face across encounter, teaching cards and registration. A small
   missing nose is a failure even when the overall silhouette and texture match.
   Separately compare it with the fixed style anchor at the same displayed width,
   at normal blog width (about 640px), and at mobile width (about 360px). Neither
   native-detail review nor reduced-size review substitutes for the other. Inspect
   the explorer's cap, face, hands and backpack, then the specimen's outline,
   equipment and shading. Check copy, Hangul, numbers,
   arrows, code labels, progress slots and stamp clearance separately. Style,
   character fidelity, instructional accuracy and legibility must all pass; a
   correct caption or PNG signature cannot compensate for a visual failure.
   When correcting style drift, inspect one Korean comparison first, then apply
   that treatment to the entire inventory. Continue within the user's established
   direction; ask only if a missing preference actually blocks the work. If a
   preview is explicitly awaiting user review, preserve current links until then.

## Localize and finish the whole set

8. **Edit accepted Korean masters into English.** Change only the listed strings;
   preserve scene, pixel density, shading, character identity, scale and layout.
   Follow the same reading order and localize registration last. Inspect every
   Korean/English pair side by side at native resolution and at blog and mobile
   widths. Repeat the feature checklist for each English file; matching Korean
   does not prove correctness if both versions share the same omission. Reject
   and correct English edits that redraw, smooth or otherwise change the scene.
9. **Save without overwriting.** Choose the next unused version for each language
   from the files actually present: `.v2.png`, `.v3.png`, and `.en.v2.png`, etc.
   Preserve older assets. Update both manuscripts' paths and meaningful alt text
   after the corresponding pair passes inspection; preserve unrelated prose edits.
10. **Close every inventory row.** Resolve the active paths from both manuscripts
    again and compare them with the planned set. Confirm one thumbnail per language,
    matching body roles, consecutive reading-order numbers, registration last, valid
    PNGs, and no stale links to superseded images. Record native-detail and
    blog/mobile review separately for each exact saved filename. Confirm visual
    review for every active asset, not just the preview or a sample; leave known
    defects open until the saved correction itself passes inspection. Do not call
    an asset problem-free based only on reduced previews or a matching language
    pair. For NO.018 this means six Korean
    and six English assets, twelve total. Report completed/expected counts and any
    remaining rows; do not call the whole set complete while a row is pending.
    Run the repository's image-path checks as well; they do not replace visual review.
