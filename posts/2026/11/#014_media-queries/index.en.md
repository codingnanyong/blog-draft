---
title: "Codigdex #03 — Media Queries: When the Viewport Narrows"
description: "HTML/CSS week 4. Explore viewports and breakpoints with the Breakpoint Knight."
tags: [html, css, codigdex, media-queries, responsive-design]
date: 2026-11-30
status: published
---

# Codigdex #03 — Media Queries: When the Viewport Narrows

![HTML/CSS observation four — the explorer and Breakpoint Knight inspect narrow and wide card layouts](./images/thumbnail.en.png)

Last time, we followed the Cascade Weaver to find out which CSS declaration wins. Now I want to place three dex cards side by side. A wide window leaves room to spare, but a narrow one leaves little space to read. Can the same HTML use a different layout?

At the fourth checkpoint waits the **Breakpoint Knight**. These notes explore how to read an environment condition and let matching CSS declarations enter the comparison.

![An encounter with the Breakpoint Knight, Lv.4 — the explorer opens a blank field guide before the knight](./images/01-breakpoint-knight-encounter.en.v2.png)

---

## Specimen info

- Dex number: NO.014
- Name: Breakpoint Knight
- Classification: HTML/CSS learning type
- Trait: applies different CSS based on viewport conditions
- Encounter rate: Very high (when presenting the same content at different screen sizes)
- Danger level: ⚠️⚠️ (a matching condition is easy to confuse with a winning declaration)

---

## First impression

Three questions go into the notes.

- Does “screen width” mean the whole monitor or the area used to lay out the page?
- Does CSS inside a condition replace all the CSS outside it?
- Should a breakpoint follow a device name or the point where content becomes uncomfortable to read?

Start with one width condition: resize a browser window and watch cards change from one column to two. A media query tests a media type and features of the environment; width is only one such feature. The [Media Queries specification](https://www.w3.org/TR/mediaqueries-5/) describes the wider syntax.

---

## Observation 1 — the viewport is the window for layout

The **viewport** is the reference area used to lay out a web page. Our `width` media query tests its width. It does not directly ask for the monitor's resolution or the width of an individual card. Resizing a desktop browser window changes this reference area ([the media-query definition of width](https://www.w3.org/TR/mediaqueries-5/#width)).

Here, `px` means CSS pixels. One CSS pixel does not always correspond to one physical pixel on a high-density screen. A device's advertised resolution therefore does not translate directly into a media-query value.

For phones, also include this setting in the HTML `<head>`.

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Without it, a mobile browser may lay out the page in a wide virtual viewport and then scale it down. `width=device-width` uses a device-width CSS-pixel reference, while `initial-scale=1` sets the initial zoom level. The tag alone does not make a layout responsive: CSS still defines the layout ([MDN's viewport guide](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport)).

---

## Observation 2 — a matching condition admits declarations

Use one column by default, then allow two when there is enough space.

```css
.specimens {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
}

@media (min-width: 640px) {
  .specimens {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
```

The parentheses after `@media` contain the condition. Inside the block, write selectors and declarations as usual. `min-width: 640px` is true when the **viewport is at least 640 CSS pixels wide**, including exactly 640px. Narrow it again and the condition becomes false, removing those declarations from consideration ([MDN's media-query guide](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using)).

![At 639px the default is one column; at 640px the matching media query allows two columns](./images/02-viewport-condition.en.png)

Grid is a CSS layout system that places children in rows and columns. Here, `1fr` represents a share of the remaining space, and `repeat(2, ...)` defines two equal tracks. `minmax(0, 1fr)` gives each track a zero minimum and a share of free space; wrapping long content needs attention too ([MDN grid-template-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-columns)). Today's focus is **when the column definition changes**, rather than all of Grid.

A media query does not increase specificity. Both `.specimens` selectors have the same specificity. These are normal declarations from the same author with other precedence conditions equal, so the later two-column declaration wins when its condition matches. The outer `display: grid` still applies. Read the result per property, just as last week.

---

## Observation 3 — start with one column and expand as needed

Writing a readable small-screen base and adding declarations for wider conditions is commonly called **mobile first**. It describes where the CSS starts; it does not identify a phone.

Save the following as `media-query.html` in UTF-8 and open it in a browser. The example text stays in English so both editions can compare the same code.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Breakpoint Knight | Codigdex</title>
    <style>
      * {
        box-sizing: border-box;
      }

      body {
        margin: 0;
        padding: 16px;
        color: #333333;
        background: #fff8ee;
        font-family: sans-serif;
        line-height: 1.6;
      }

      main {
        max-width: 960px;
        margin: 0 auto;
      }

      .specimens {
        display: grid;
        grid-template-columns: minmax(0, 1fr);
        gap: 16px;
      }

      .specimen {
        min-width: 0;
        padding: 16px;
        border: 2px solid #9b3e16;
        overflow-wrap: anywhere;
      }

      @media (min-width: 640px) {
        .specimens {
          grid-template-columns: repeat(2, minmax(0, 1fr));
        }
      }

      @media (min-width: 960px) {
        .specimens {
          grid-template-columns: repeat(3, minmax(0, 1fr));
        }
      }
    </style>
  </head>
  <body>
    <main>
      <h1>HTML/CSS field notes</h1>
      <div class="specimens">
        <article class="specimen">
          <h2>Structure Sprout</h2>
          <p>Give content a meaningful structure.</p>
        </article>
        <article class="specimen">
          <h2>Style Shell</h2>
          <p>Read content, padding, border, and margin.</p>
        </article>
        <article class="specimen">
          <h2>Cascade Weaver</h2>
          <p>Follow the declaration the browser chooses.</p>
        </article>
      </div>
    </main>
  </body>
</html>
```

`gap` sets space between cards. `max-width` caps the content area so it does not keep growing. The `box-sizing: border-box` rule at the top carries over from our Style Shell observation. The card's `min-width: 0` is a CSS property, not a media condition. The name is the same, but inside `@media` parentheses it tests the viewport width, while as a declaration it sets the element's minimum width. Here it lets a card shrink to fit its column even when its content is long. `overflow-wrap: anywhere` lets an otherwise unbroken string wrap when necessary.

The expected layouts follow. Every width here is a **viewport width**.

- 639px: neither width condition matches → one column.
- 640px: `min-width: 640px` matches → two columns.
- 959px: `min-width: 640px` matches → two columns.
- 960px: both `min-width: 640px` and `min-width: 960px` match → three columns.

![The one-column base expands to two columns at 640px and three at 960px](./images/03-mobile-first-flow.en.png)

At 960px, both conditions are **true at the same time**. This is not an `if / else` that chooses only the 960px block. With equal specificity and other precedence conditions tied, the later three-column declaration wins. Other properties declared outside the queries or inside the 640px query may still apply alongside it.

---

## Observation 4 — the cascade continues at breakpoints

A **breakpoint** is a boundary where a condition changes the layout. Here, the boundaries are 640px and 960px. A larger number does not make a declaration stronger.

Copy the original file before experimenting.

1. Reverse only the two `@media` blocks. At 960px and wider, both still match, but the now-later 640px block leaves two columns.
2. Restore the original order. Change only the selector inside the 640px block to `main .specimens`. Its higher specificity now leaves two columns even at 960px and wider.
3. Restore the original selector before the next observation.

![At 960px both queries match; with equal specificity, the declaration appearing later wins](./images/05-query-cascade.en.png)

The first experiment is about source order; the second is about specificity. Check the condition first, then follow the cascade among eligible declarations. Today's example has no other factors such as `!important` or layers, so last week's comparison still applies.

---

## Observation 5 — observe the content, beyond device names

640px and 960px are starting points for this example, not standard boundaries dividing every phone, tablet, and desktop. Add realistic text and card counts, start narrow, and widen the viewport to see when two or three columns have enough reading space. [web.dev's responsive-design guide](https://web.dev/articles/responsive-web-design-basics#breakpoints) also recommends choosing breakpoints around content.

Use the responsive view in browser developer tools to check the page.

1. Return to the original example and compare 639 / 640 / 959 / 960px, testing both sides of each boundary.
2. Select `.specimens`, inspect which conditions are active, and check the winning `grid-template-columns`. Computed styles may show resolved track widths rather than `repeat(...)`.
3. Try a narrow width such as 320px and arbitrary widths between breakpoints. Look for horizontal scrolling and clipped text.
4. Make card sentences longer and zoom in to read. Check whether only the short example at a few fixed widths looked comfortable.

If the columns do not change on a small screen, inspect the viewport setting and query condition first. If the condition matches but the layout differs, check selectors and source order. If text overflows, inspect fixed widths and content such as unbroken strings that can impose a minimum size.

Width is only one media feature. For example, `prefers-reduced-motion` checks a user's preference for less motion. Looking beyond layout to the conditions under which people use the page also matters when examining accessibility ([MDN prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion)).

---

## Summary

- A `width` media query tests the viewport width in CSS pixels.
- Include viewport metadata and define the actual layout with flexible CSS.
- Start with a base layout and add declarations under `min-width` conditions.
- A matching condition admits declarations; it does not increase specificity.
- Multiple conditions can match together. The cascade still decides the final value.
- Choose breakpoints around content, testing both sides and widths in between.

---

## Codigdex notes

With the Structure Sprout, we read content roles; with the Style Shell, box boundaries; with the Cascade Weaver, why a value wins. Beside the Breakpoint Knight, the notes add **the environment conditions under which a value can apply**.

Narrowing the window involves more than shrinking a copy of the dex. It means choosing a layout that keeps the same content readable as available space changes.

Time to register the fourth specimen. **NO.014 Breakpoint Knight** — applies different CSS based on viewport conditions. Four of the HTML/CSS chapter's five slots are filled.

![NO.014 Breakpoint Knight registration card — HTML/CSS learning type, applies CSS based on viewport conditions, progress 4/5](./images/04-breakpoint-knight-registration.en.png)
