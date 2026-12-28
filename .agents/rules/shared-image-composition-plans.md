# Durable image composition plans

Use this file with `shared-images.md`. It records the composition decisions that must survive across weeks; the post drafts remain authoritative for the exact teaching point and visible copy.

## Shared visual frame

- Korean is the master composition. English changes text only.
- Use sparse retro 16-bit pixel art, warm cream negative space, thick near-black outlines, burnt-orange accents, and restrained brown details.
- Fix pixel density to an original approved Git-chapter image of the same role. Use later posts for layout continuity and the current game asset for character identity; neither may replace the original pixel-style anchor. Characters need visible square clusters and stepped contours at blog width, not smooth high-resolution illustration with pixel-looking borders.
- Keep every visible string explicit in the generation prompt. Do not invent small UI copy, pseudo-code, logos, or watermarks.
- The explorer wears an orange cap and jacket, has black hair and a backpack, and holds a field guide. The explorer appears only where the role plan calls for one.

## Role plans

### Thumbnail

- Canvas: wide landscape near `1.91:1` with safe card-crop margins.
- Layout: one large double-border title panel on the left or upper half; one clear explorer/specimen scene on the right or lower half.
- Information density: large series/topic copy only. The scene may be richer than body images but still keeps cream negative space.
- Avoid: tiny captions, crowded scenery, detailed rooms, bookshelves, or multiple competing diagrams.

### 01 — encounter

- Canvas: square `1:1`, sparse classic RPG battle screen.
- Upper left: specimen name, `Lv.<week>`, and exactly one HP bar.
- Stage: explorer at lower left; one specimen or the required specimen group at upper right; otherwise empty cream space.
- Bottom: one large double-border dialogue box containing the encounter line.
- Avoid: scenery, teaching diagrams, command menus, desks, and extra panels.

### 02 — first concept

- Canvas: square `1:1` teaching card.
- Top: one thin double-border title panel.
- Center: one simple two- or three-part comparison using large icons; a small explorer/specimen pair may guide the explanation.
- Bottom: one short takeaway panel.
- Avoid: a second battle screen, long prose, tiny labels, or decorative code.

### 03 — process or second concept

- Canvas: square `1:1` process card.
- Top: one framed title.
- Center: one dominant timeline, path, or flow diagram. The explorer may participate in the process.
- Bottom: one short takeaway panel.
- Keep arrows and states unambiguous; do not mix a battle UI into the diagram.
- Match the order and meaning of the post's numbered procedure. Do not insert a setup command as a numbered action when the prose step is a verification or decision.

### Explanatory (optional, unlimited)

- Canvas: square `1:1`, laid out like `02` (comparison) or `03` (flow).
- Purpose: make one step, comparison, or pitfall in the prose easier to read. Readability outranks a low image count.
- Content: the post's own example names, paths, and commands; one framed title and one short takeaway panel.
- Placement: next to the paragraph it explains, numbered in reading order with the other body images, always before the registration card.

### Registration (last number)

- Canvas: square `1:1` registration card with a thick black/orange frame.
- Header: black `코딩 도감 등록` panel or its English localization.
- Left: a clean specimen portrait containing only the registered specimen or specimen group, centered on a completely blank warm-cream field.
- The portrait window has no explorer, hands, notebook, backpack, hat, props, ground line, soil, grass, plants, rocks, scenery, or cast shadow.
- Right: number/name, type and trait panels, approval stamp, and exactly five progress slots with the current chapter count filled.
- Bottom: full-width black completion panel. Use the individual registration message each week and the whole-chapter completion message only in the final week.
- Never label the card as an observation log.

## Current composition registry

Body images are numbered in reading order, so the registry columns name roles rather than file numbers. Through NO.015 the registration file is `04` and extra images are `05`+; from NO.016 the registration card takes the last number. English assets reuse the same composition and replace text only. `thumbnail` files are publication covers even when older Markdown does not embed them in the body.

| Specimen | Thumbnail | Encounter | Concept | Process | Registration (last) | Explanatory (as needed) |
| --- | --- | --- | --- | --- | --- | --- |
| NO.001 Git Sprout | First Git observation with explorer, field guide, and Git Sprout | Wild Git encounter | Working tree / staging / local repository | `add → commit → push` | Git Sprout alone on blank cream; 1/5 | — |
| NO.002 Branch Twins | Branch and merge topic cover | Branch and Merge appear together | Branch as parallel worlds from one starting point | Merge combines another timeline into the current branch | Branch Twins alone on blank cream; 2/5 | — |
| NO.003 Conflict Rewinder | Undo and merge-conflict topic cover | Undo tools and merge conflict appear | Compare `reset`, `revert`, and `restore` targets | The moment a merge conflict occurs | Conflict Rewinder group alone on blank cream; 3/5 | — |
| NO.004 Remote Rebaser | Remote repository and rebase topic cover | Remote and Rebase appear together | Compare `fetch`, `pull`, and `push` | Rebase moves the base point, before/after | Remote Rebaser pair alone on blank cream; 4/5 | — |
| NO.005 Workflow Guardian | Final Git observation and collaboration workflow | Team workflow encounter | Issue / Branch / Commit agreements | Feature → PR → Review → Main | Workflow Guardian alone on blank cream; all 5/5 filled, Git chapter complete | — |
| NO.006 Shell Scout | Shell Cave entrance; explorer meets Shell Scout | Shell Scout `Lv.1` RPG encounter | Terminal as input/output window vs shell as command interpreter | Filesystem location flow: `pwd → ls → cd` | Shell Scout alone on blank cream; Linux chapter 1/5 | — |
| NO.007 Path Forager | Deeper in the Shell Cave; explorer meets the Path Forager unfolding a path map at a fork | Path Forager `Lv.2` RPG encounter | Absolute path (from `/`) vs relative path (from the working directory) reaching the same `notes` | File-handling flow: `mkdir → cp → mv (rename) → mv (move) → rm` | Path Forager alone on blank cream; Linux chapter 2/5 | 05 quoted vs unquoted `*.log` pattern; 06 find → check → rm before deleting |
| NO.008 Permission Guard | Locked Shell Cave door; explorer meets the key-and-shield guard | Permission Guard `Lv.3` RPG encounter | `-rw-r--r--` split into type / owner / group / others | `./run.sh` denied → `chmod 755 run.sh` → check → run | Permission Guard alone on blank cream; Linux chapter 3/5 | 05 file vs directory rwx (deletion needs directory w+x); 06 octal 755; 07 inspect owner and identity before choosing a fix |
| NO.009 Pipe Engineer | Fourth Linux observation among copper pipes; Korean thumbnail v2, English v2 uses `Linux · Observation 4` | Pipe Engineer `Lv.4` RPG encounter | v2: `grep ERROR app.log` stdout → `wc -l` stdin → `2`; distinguish lowercase ell with `l = lines` | v2: `ps -p` target check → `kill` SIGTERM → `ps -p` recheck → investigate why if still present; Korean title uses 시그널 | Pipe Engineer alone on blank cream; Linux chapter 4/5, exactly five slots | 05 overwrite two lines vs append four; 06 stdout/stderr routing and redirect order; 07 PID vs job number, foreground/background, logout limit |
| NO.010 Kernel Guardian | Deepest part of the Shell Cave; explorer faces the Kernel Guardian; English v2 keeps the title clear of the explorer's cap | Kernel Guardian `Lv.5` RPG encounter | User space (shell, apps, systemd) → system calls → kernel → hardware; systemd stays outside the kernel | v2: firmware → bootloader → kernel with optional initramfs → PID 1 (systemd) → services, labeled as a typical systemd host | Kernel Guardian alone on blank cream; all 5/5 filled, Linux chapter complete | 05 `cat app.log` asks the kernel through `openat → read → write`; 06 v2 `is-active` vs `is-enabled` as independent checks, with orange/brown state colors instead of green/red |
| NO.011 Structure Sprout | v2: actual Lv.1 game sprite, orange bare chest/neck, small brick shell and trowel | v2: same game creature, `Lv.1` | v2: `div.title` vs `h1 + p`, game identity | v2: Content → regions → headings → browser check, game identity | v4: actual game creature WITH trowel, `HTML/CSS 학습형` and semantic-HTML trait; exactly 1/5 | 07 v4 element anatomy; 05 v3 page-region map; 06 v4 link vs button; all use Lv.1 game identity |
| NO.012 Style Shell | v2: actual game sprite identity; bare head, small triangular trowel, layered shell | v2: same game creature, `Lv.2` RPG encounter | v3: content/padding/border/margin with four leaders; game identity | v4: both widths 200px; border boxes 244px vs 200px, contents 200px vs 156px; game identity | v2: game creature on blank cream, `HTML/CSS 학습형`, four-layer calculation trait; exactly 2/5 slots | 05 v3: positive 30px/20px vertical margins overlap in one 30px gap; game identity |
| NO.013 Cascade Weaver | Third HTML/CSS observation, overlapping CSS cards and actual game Weaver | Game staff/cape/shell/blue-orange ribbons; `Lv.3` encounter | IDs/classes/types table: p 001, .note 010, .field-note .note 020, #specimen 100 | Inside .field-note: 020 wins #9b3e16; outside: tied 010, later .highlight wins #245a81; normal-declaration scope | Actual game Weaver with all fixed gear on blank cream, HTML/CSS learning type and game trait, exactly first 3 of 5 slots filled; English v2 footer NO.013 Registered | 05 v2 (KO/EN): inherited body #333333 vs directly declared .highlight #245a81; .note remains #6a4a2c in the example |

| NO.015 Responsive Layout Paladin | Final HTML/CSS observation: keyboard and focused-page icons with actual Lv.5 game paladin | Actual game paladin and blank guide; Lv.5 RPG encounter | h1 → heading, a with href → link, associated label/input → named checkbox | After skip to main: Tab focuses checkbox, Space toggles, Tab reaches summary; Shift + Tab returns | Actual game paladin with fixed staff/armor/shield alone on blank cream, game accessibility trait; exactly 5/5 filled, HTML/CSS chapter complete | 05: informative image → describe content; decoration → empty alt; image-only link → describe purpose |

## NO.018 correction baseline

Use these versioned files in `posts/2026/12/#018_events/images/` as additional
comparisons for the coarse-pixel correction. They do not replace the original Git
style anchors or imply publication approval. Do not automatically advance this
baseline to whatever image was generated most recently.

Known defect from user feedback: the `01`–`04` files below omit Event Spark's
black nose in both languages (eight images). Their coarse-pixel rendering can
inform style only; their faces are not an accepted identity reference. Keep this
defect open until versioned corrections are saved and inspected at native size.
The thumbnail and `05` retain the nose; use the actual game sprite and `05` for
its shape and position, below and between the eyes. This registry does not claim
that those eight corrections have already been made.

| Role | Korean | English |
| --- | --- | --- |
| Thumbnail | `thumbnail.v2.png` | `thumbnail.en.v2.png` |
| Encounter | `01-event-spark-encounter.v2.png` | `01-event-spark-encounter.en.v2.png` |
| Concept | `02-register-and-call.v2.png` | `02-register-and-call.en.v2.png` |
| Process | `03-event-bubbling.v2.png` | `03-event-bubbling.en.v2.png` |
| Explanatory | `04-default-and-propagation.v3.png` | `04-default-and-propagation.en.v3.png` |
| Registration | `05-event-spark-registration.v2.png` | `05-event-spark-registration.en.v2.png` |

- Rendering: visible coarse square clusters and stepped character contours,
  sparse cream space, near-black outlines, restrained orange/brown/gold and flat
  shading. Keep readable labels separate from the coarser sprite grid.
- Identity: `NO.018`, 이벤트 불꽃 / Event Spark, `Lv.3`, JavaScript learning type,
  chapter progress exactly three of five slots. Resolve the game asset
  `monsters/ch04.javascript/event-spark-lv3.png` under
  `packages/game-assets/files/` in the game repository; the older blog reference
  is not the same file.
- Preserve the small black nose below and between the eyes in every visible
  front/three-quarter face; coarse pixels must not merge it away. Check it
  explicitly in all roles and both languages, including smaller teaching sprites.
- Preserve the brown chest pouch with four buttons in a 2×2 arrangement, lights
  in both hands, cream wings, two antennae with one main light each, and the
  tail's yellow marking and yellow tip. Do not import Callback Fox's forehead
  gem, curly-bracket tail or diamond markings from NO.017 layout references.
- Preserve the corrected explorer proportions in `04`, comparable to `02`.
  Style work must not make the explorer tiny again or change the instructional UI.
- Bubbling: `span` → `button#record` → `section#field`; `target: SPAN` stays fixed.
  `currentTarget` is `record`, then `field`; do not attach it to `span`, which has
  no listener in this example.
- Default/propagation: two independent paths. `preventDefault()` blocks form
  submission's default action; `stopPropagation()` blocks propagation to the
  parent. Exactly one blocking X per path, with no suggestion that either method
  substitutes for the other. Keep the registration trait clear of the stamp.

## Persistence and versioning

- Never overwrite an accepted asset. Save changes as the next sibling version, such as `.v2.png`; English uses `.en.v2.png`.
- Update both Markdown paths and meaningful alt text after accepting a new version.
- Inspect Korean first, then localize and inspect English. Reject malformed text, composition drift, incorrect specimen identity, or incorrect progress slots.
