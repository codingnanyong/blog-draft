---
title: "Codigdex #03 — Accessibility: More Than One Way In"
description: "HTML/CSS week 5. Close the chapter by exploring keyboard access, names, contrast, and zoom."
tags: [html, css, codigdex, accessibility, web-accessibility]
date: 2026-12-07
status: published
---

# Codigdex #03 — Accessibility: More Than One Way In

![The final HTML/CSS observation — the explorer and Responsive Layout Paladin inspect a keyboard path through a page](./images/thumbnail.en.png)

Last time, we changed the number of dex-card columns with the viewport width. The layout made room for text on a narrow screen. But is fitting the cards on screen enough to finish the observation? I want to know whether the same content is still within reach when the mouse is set aside.

At the final checkpoint of the HTML/CSS chapter waits the **Responsive Layout Paladin**. Its name suggests layout, but the concept it guards this week is **accessibility**: making a page usable by people with different needs, including people using keyboards and assistive technology.

![An encounter with the Responsive Layout Paladin, Lv.5 — the explorer holds a blank field guide before the staff-bearing paladin in layered armor](./images/01-paladin-encounter.en.png)

---

## Specimen info

- Dex number: NO.015
- Name: Responsive Layout Paladin
- Classification: HTML/CSS learning type
- Trait: makes a page usable with keyboards and assistive technology
- Encounter rate: Very high (when reading content or using links and inputs)
- Danger level: ⚠️⚠️⚠️ (visual appearance alone can be mistaken for usability)

---

## First impression

The questions change at this checkpoint.

- Is text that looks like a heading also exposed as a heading to assistive technology?
- Can I tell where I am while moving with the keyboard?
- Do images and inputs communicate their meaning beyond their visual appearance?
- Is there still room to read and operate the page after enlarging the text?

These notes follow a small dex page through structure, keyboard interaction, names, and reading conditions. Rather than expecting one attribute to solve accessibility, I am checking several paths to the same content. The experiments are a starting point, not an assessment of full WCAG conformance.

---

## Observation 1 — give the appearance a role and a name

Semantic HTML from week one returns. An `<h1>` does more than make text large: it communicates a heading. A `<main>` identifies the primary content. Screen reader users can use this structure to navigate by regions and headings ([WAI's page-structure guide](https://www.w3.org/WAI/tutorials/page-structure/)).

Choose links and buttons by their roles too. Start with an `<a>` with an `href` for navigation, and a `<button>` for an action.

```html
<a href="#checks">Read the checklist</a>
<button type="button">Save observation</button>
```

The link navigates to `id="checks"` in the example below. The button has a name and default keyboard interaction, but this code does not implement saving. That behavior needs a separate implementation. The basic activation keys for the button pattern are `Enter` and `Space` ([WAI's button pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/)).

Writing `<div role="button">` can communicate a role, but does not automatically add focusability or keyboard behavior. ARIA communicates semantics to assistive technology. When an appropriate HTML element already exists, start with its built-in behavior ([WAI's principles for using ARIA](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/)).

A **role** identifies the kind of element; an **accessible name** identifies which one it is. Examples include the button's `Save observation` text and the checkbox's associated label below.

![Structure and names — h1 communicates a heading, a with href a link, and an input associated with a label a named checkbox](./images/02-role-and-name.en.png)

---

## Observation 2 — follow the keyboard's route

Reading a page with a keyboard does not mean pressing `Tab` through every sentence. `Tab` generally moves among focusable elements, such as links and inputs. Screen readers also provide separate reading and heading-navigation commands. Reading order and `Tab` order are different things to inspect.

For this example, observe these keys.

- `Tab`: move to the next focusable element.
- `Shift + Tab`: move to the previous focusable element.
- `Enter`: follow the focused link.
- `Space`: check or uncheck the focused checkbox.

**Focus** is the location that receives keyboard input. `:focus-visible` matches when the browser determines that a focus indicator is needed; keyboard navigation is a typical case. Keep the current location visible instead of removing its outline ([WCAG's explanation of visible focus](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)).

```css
:focus-visible {
  outline: 3px solid #245a81;
  outline-offset: 4px;
}
```

The default `Tab` order is influenced by document structure. Moving only the visual positions with CSS can make visual and keyboard order diverge. Inspect the HTML content order before rebuilding the sequence with positive `tabindex` values ([WAI's explanation of focus order](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)).

---

## Observation 3 — open a small dex page with the keyboard

Save the following as a UTF-8 file named `accessibility.html` and open it in a browser. The example text stays in English so the Korean and English notes use the same experiment. The checkbox and disclosure use built-in HTML behavior.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Accessible field notes | Codigdex</title>
    <style>
      * {
        box-sizing: border-box;
      }

      body {
        margin: 0;
        padding: 1rem;
        color: #333333;
        background: #fff8ee;
        font-family: sans-serif;
        line-height: 1.6;
      }

      header,
      main {
        max-width: 60rem;
        margin: 0 auto;
      }

      a {
        color: #9b3e16;
        text-decoration: underline;
      }

      :focus-visible {
        outline: 3px solid #245a81;
        outline-offset: 4px;
      }

      nav ul {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem 1.5rem;
        padding-inline-start: 1.5rem;
      }

      .cards {
        display: grid;
        grid-template-columns: minmax(0, 1fr);
        gap: 1rem;
      }

      .card {
        min-width: 0;
        padding: 1rem;
        border: 2px solid #9b3e16;
        overflow-wrap: anywhere;
      }

      label,
      summary {
        cursor: pointer;
      }

      @media (min-width: 48rem) {
        .cards {
          grid-template-columns: repeat(2, minmax(0, 1fr));
        }
      }
    </style>
  </head>
  <body>
    <header>
      <a href="#field-notes">Skip to field notes</a>
      <nav aria-label="Field notes">
        <ul>
          <li><a href="#specimen">Specimen</a></li>
          <li><a href="#checks">Checklist</a></li>
        </ul>
      </nav>
    </header>
    <main id="field-notes" tabindex="-1">
      <h1>HTML/CSS field notes</h1>
      <div class="cards">
        <section id="specimen" class="card">
          <h2>Responsive Layout Paladin</h2>
          <p>NO.015: keep the page readable and operable.</p>
          <label for="observed">
            <input id="observed" type="checkbox">
            Observation complete
          </label>
        </section>
        <section id="checks" class="card">
          <h2>Checklist</h2>
          <details>
            <summary>Keyboard checks</summary>
            <ul>
              <li>Find the current focus.</li>
              <li>Toggle the checkbox with Space.</li>
              <li>Return with Shift + Tab.</li>
            </ul>
          </details>
        </section>
      </div>
    </main>
  </body>
</html>
```

`lang="en"` identifies the example's primary language. Change it to `ko` if the content is rewritten in Korean. The `nav` element's `aria-label` names the navigation region. The checkbox's `id` matches its label's `for`, associating the two. The visible text `Observation complete` becomes the checkbox's name ([WAI's guide to labeling controls](https://www.w3.org/WAI/tutorials/forms/labels/)).

The first link provides a route past repeated navigation to the main content. On its target, `main`, `tabindex="-1"` allows focus without adding the element to the regular `Tab` sequence. There is no need to add `tabindex="0"` to every heading or paragraph ([WAI's skip-link technique](https://www.w3.org/WAI/WCAG22/Techniques/general/G1)).

Set the mouse aside and check this sequence. If focus is in the browser's interface, move into the page first.

1. Use `Tab` to reach `Skip to field notes`. Check that its outline is visible.
2. Use `Enter` to move to the main content, then press `Tab`. The checkbox is the next control.
3. Press `Space` to check the checkbox and again to uncheck it. Compare this with clicking its label, which should toggle the same checkbox.
4. Press `Tab` to reach `Keyboard checks`. Use `Enter` to expand it, inspect the content, and collapse it again.
5. Use `Shift + Tab` to return to the checkbox. Check that the reverse route works too.

![After skipping to main content, Tab reaches the checkbox, Space toggles it, and Tab moves to the summary](./images/03-keyboard-path.en.png)

The browser handles checking the checkbox and expanding the details. The example does not persist observations to a file. If a screen reader is available, also inspect the checkbox's name, role, and checked state, and the summary's expanded state. Exact announcements can vary with the browser and assistive technology combination.

---

## Observation 4 — connect images and inputs to their meaning

When adding an image, first consider **what information it conveys in this location**, rather than its filename. If the paladin's appearance is the subject of the observation, a description like this can work. Replace `paladin.png` with the actual image path.

```html
<img src="paladin.png" alt="An orange paladin holding a staff beside layered armor.">
```

If the same image only decorates nearby text and adds no information, use empty alternative text.

```html
<img src="paladin.png" alt="">
```

`alt=""` differs from omitting `alt`. Explicitly supply an empty value for a decorative image. If an image is the only content of a link or button, communicate the link's purpose or the button's action rather than just the picture's appearance. Explain the essential information in complex diagrams in the body text too. The same image can need different descriptions depending on its use ([WAI's alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/)).

![Image purposes — describe the information for informative images, use empty alt for decoration, and describe the purpose when an image is a link's only content](./images/05-image-purpose.en.png)

Connect input names to visible descriptions too. For text inputs, use `placeholder` for an example or hint, not as a substitute for a persistent visible label. An associated `label`, like the checkbox's in the example, connects the visible name to the control.

---

## Observation 5 — keep content readable as colors and sizes change

Do more than judge text and background by eye. WCAG 2.2's text contrast minimum at Level AA is **4.5:1 for ordinary text** and **3:1 for large text**. Large text means roughly at least 24 CSS px, or bold text at least about 18.7 CSS px. Exceptions include inactive components and logos, so the ratios do not apply identically to every pixel ([WCAG's explanation of minimum contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)).

The example uses `#333333` for body text, `#9b3e16` for links, and `#fff8ee` for the background. Check the actual foreground and background combinations with a contrast tool. Links retain underlines so color is not their only identifying cue. Checkbox selection likewise uses the browser's checkmark rather than only a change of color.

Last week's responsive layout also connects to **reading with magnification**. Check these conditions separately.

1. Set the browser to 200% zoom and inspect text and controls for clipping or overlap.
2. Inspect this example at 320 CSS px wide. Check that text wraps and the two cards form one column.
3. Also inspect a wide window at 400% zoom. Starting at a viewport width of 1280 CSS px and zooming to 400% gives roughly the equivalent of 320 CSS px in width.
4. Make the checkbox's label longer and repeat. Do not hide horizontal overflow by clipping the content with `overflow: hidden`.

Text enlargement to 200% and reflow at 320 CSS px are separate criteria. Reflow focuses on preserving information without usually requiring scrolling in two directions. Parts that need a two-dimensional layout for their meaning, such as maps or data tables, have exceptions ([WCAG's explanation of text resizing](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), [WCAG's explanation of reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)).

Automated tools help find missing labels and some contrast problems. Their scores alone do not establish whether a name communicates the actual purpose or keyboard navigation makes sense. Keep direct reading and interaction checks alongside them ([WAI's evaluation-tools guide](https://www.w3.org/WAI/test-evaluate/tools/)).

---

## Summary

- Start with meaningful HTML elements for roles and built-in behavior.
- Distinguish `Tab` navigation from reading, and keep the current focus visible.
- Give inputs associated labels and images alternative text suited to their purpose.
- Check text contrast and communicate with underlines, words, or marks as well as color.
- Test enlargement and narrow widths separately, preserving content and controls.
- Add direct keyboard and assistive technology checks to automated results.

---

## Codigdex note

Structure Sprout introduced content's meaning, and Style Shell the boundaries of its boxes. With Cascade Weaver, we followed the order in which values survive; with Breakpoint Knight, we read the environment's conditions. Before the final paladin, the question becomes whether that structure and layout provide **connected paths for different ways of reading and interacting**.

While HTML and CSS shape the appearance, they also shape a person's route to a heading, through a link, or into an input. The chapter's last slot carries a question about checking those routes.

The next chapter is JavaScript. With NO.016 Script Spark, the next observation will start with variables: connecting values to names.

The fifth specimen joins Codigdex. **NO.015 Responsive Layout Paladin** — makes a page usable with keyboards and assistive technology. All five slots in the HTML/CSS chapter are filled.

![NO.015 Responsive Layout Paladin registration card — HTML/CSS learning type, makes a page usable with keyboards and assistive technology, progress 5/5 and HTML/CSS chapter complete](./images/04-paladin-registration.en.png)
