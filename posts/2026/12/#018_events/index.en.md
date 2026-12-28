---
title: "Codigdex #04 — Events: Responding to What Happens"
description: "JavaScript week 3 — observing listener registration, event bubbling, and default behavior."
tags: [javascript, codigdex, events, addEventListener, bubbling]
date: 2026-12-28
status: published
---

# Codigdex #04 — Events: Responding to What Happens

![Third JavaScript observation — the explorer and Event Spark follow a signal starting from a button](./images/thumbnail.en.v2.png)

Last week ended with callbacks: hand a function to another function, and let the receiver call it. I still wrote the line that made the call. A button is different, because I have no idea when someone will press it. Does my code have to keep watching the button?

At the third checkpoint waits **Event Spark**. It guards the **event**, a signal that something such as a click or an input has happened. To follow that signal, I’ll build a “Record encounter” button that counts up each time it is pressed.

![An encounter with Event Spark Lv.3 — the explorer holds a field guide opposite an orange creature with cream wings and glowing antennae](./images/01-event-spark-encounter.en.v2.png)

---

## Specimen info

- Dex number: NO.018
- Name: Event Spark
- Type: JavaScript learning type
- Trait: Notifies code that an action such as a click occurred
- Encounter rate: Very high, around buttons, input fields, and forms
- Risk: ⚠️⚠️ (easy to confuse registration with execution, or propagation with default behavior)

---

## First impression

When I first tried to make a button respond to clicks, these were the things that confused me.

- I wrote the function, so why does nothing happen when I click?
- I added parentheses, so why does it run before I click?
- I clicked once, so why are there two log lines…?

Back then I copied an `addEventListener` line from a search result, and if it worked, I moved on. I never thought about who was calling the function.

It turns out nobody has to watch the button. I can leave a request with the browser: “when this button gets a click, call this function.” That is why the code names a button, an event type such as `"click"`, and a function to run.

The function left with the browser is called an event **listener**. Many people say **handler** instead, and in this post you can treat the two as the same thing ([MDN introduction to events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events)).

---

## Observation 1 — Pass the function value when registering

Each HTML block below is a complete page. Save it as `events.html`, open it in a browser, and keep the developer tools Console open. For the next example, replace the whole file and reload. Pasting the code into the console several times piles up listeners and changes the results, so stick with the file.

The first page has a button and a paragraph for the count. JavaScript finds and changes page elements through the **DOM**. `document.querySelector("#record")` finds the element with `id="record"`, and `textContent` changes the text inside it.

```html
<!doctype html>
<html lang="en">
  <meta charset="utf-8" />
  <title>Event observation</title>
  <button id="record" type="button"><span>Record encounter</span></button>
  <p id="note" aria-live="polite">Encounters: 0</p>

  <script>
    const button = document.querySelector("#record");
    const note = document.querySelector("#note");
    let encounterCount = 0;

    function recordEncounter(event) {
      encounterCount = encounterCount + 1;
      note.textContent = "Encounters: " + encounterCount;
      console.log(event.type);
      console.log(event.target.tagName);
      console.log(event.currentTarget.id);
    }

    button.addEventListener("click", recordEncounter);
    console.log("Ready");
  </script>
</html>
```

`addEventListener` leaves the request. The event type goes first and the function second. Event names have no `on` prefix, so with `"onclick"` the button stays silent ([MDN addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener)).

When the page opens, the console shows only `Ready` and the paragraph says `Encounters: 0`. `recordEncounter` has been registered but has not run yet. Press the button and the count goes to `1`, then `2`.

Last week’s parentheses cause trouble here too. `recordEncounter` is the function value, while `recordEncounter()` means “call it now.” Try changing the registration line to this:

```js
button.addEventListener("click", recordEncounter());
```

The count jumps to `1` before anyone presses anything, and then a `TypeError` appears. The browser didn’t make this call, so nothing was passed in for `event`, and reading `type` from `undefined` failed. The registration never finishes, and `Ready` is never printed.

I added those parentheses myself the first time. I thought a function name always needed them. I kept staring at the button’s HTML, but the problem was in the registration line.

There is a reason `<script>` sits below the button. If the script looks for the button before it exists, `querySelector` returns `null`, and you can’t add a listener to `null`. A typo in the selector leads to the same error.

![Listener registration versus immediate invocation — recordEncounter passes the function value, while recordEncounter() runs the body now](./images/02-register-and-call.en.v2.png)

---

## Observation 2 — The event object describes what happened

When the browser calls a listener, it passes in an **event object**. That is the `event` in the first example. It’s an ordinary parameter, so any name works.

Open the first example again and click the text on the button. Three lines appear:

- `event.type` is `click`
- `event.target.tagName` is `SPAN`
- `event.currentTarget.id` is `record`

I pressed a button, but `target` says `SPAN`. The text sits in a `<span>` inside the button, so the `<span>` is what got clicked, and the button is what has the listener. **`target` is the element that was clicked; `currentTarget` is the element the listener is attached to.** Click near the button’s edge, away from the text, and `target` becomes `BUTTON` as well.

Be careful when logging the whole `event`. `currentTarget` only has a value while the listener is running, so it may show as `null` when you expand the object later. That’s why the example logs each value separately ([MDN currentTarget](https://developer.mozilla.org/en-US/docs/Web/API/Event/currentTarget)).

---

## Observation 3 — The same click also reaches a parent’s listener

What happens if the `<section>` around the button gets the same listener? Replace the file with this code and click the button’s text again.

```html
<!doctype html>
<html lang="en">
  <meta charset="utf-8" />
  <title>Event bubbling</title>
  <section id="field">
    <h1>Encounter field</h1>
    <button id="record" type="button"><span>Record encounter</span></button>
  </section>

  <script>
    const button = document.querySelector("#record");
    const field = document.querySelector("#field");

    function logEvent(event) {
      console.log(event.type, event.target.tagName, event.currentTarget.id);
    }

    button.addEventListener("click", logEvent);
    field.addEventListener("click", logEvent);
  </script>
</html>
```

One click prints two lines.

```text
click SPAN record
click SPAN field
```

The first time I saw a log like this, I thought my mouse was broken and double-clicking, so I kept pressing the button to check. But there really was only one click. The same event visited the button and then went up to the surrounding `<section>`. This movement from an inner element up through its ancestors is called **bubbling**. `target` is `SPAN` on both lines, while `currentTarget` changes from `record` to `field`.

![Click event bubbling — delivery travels from span through button to section; target stays SPAN while currentTarget changes from record to field](./images/03-event-bubbling.en.v2.png)

Click the heading instead and you get a single line, `click H1 field`. The button isn’t on the way up from the heading. Being nearby doesn’t trigger a listener; only the ones along that upward path run.

There is also a **capturing** phase that travels down from the ancestors, but a listener added with the default options runs during bubbling. Some events don’t bubble at all, so check the docs when you use something other than `click` ([MDN event bubbling](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling)).

---

## Observation 4 — Canceling default behavior differs from stopping propagation

Click a link and the page navigates. Submit a form and the browser sends the data and loads a page. The browser does this on its own, and adding a listener doesn’t stop it. If I want a form to leave a note on the page, that reload would wipe the note out.

That is exactly what happened with my first form. The log flashed in the console and vanished, so I assumed my code hadn’t run. It had. The page just loaded again right after.

Switch to the code below, type `Event Spark`, and press **Save note**.

```html
<!doctype html>
<html lang="en">
  <meta charset="utf-8" />
  <title>Encounter form</title>
  <section id="field">
    <form id="encounter-form">
      <label for="specimen-name">Specimen name</label>
      <input id="specimen-name" name="specimen" required />
      <button type="submit">Save note</button>
    </form>
    <p id="note" aria-live="polite">No note yet</p>
  </section>

  <script>
    const form = document.querySelector("#encounter-form");
    const input = document.querySelector("#specimen-name");
    const note = document.querySelector("#note");
    const field = document.querySelector("#field");

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      note.textContent = "Encounter: " + input.value;
      console.log("form", event.defaultPrevented);
    });

    field.addEventListener("submit", (event) => {
      console.log("field", event.defaultPrevented);
    });
  </script>
</html>
```

The page keeps `Encounter: Event Spark`, and the console prints `form true` and `field true`. `preventDefault()` canceled the submission, so the page stayed put. The `true` comes from `defaultPrevented`, which tells you the default behavior was canceled. The outer `field` listener ran too, because canceling the default doesn’t stop bubbling.

To stop bubbling, use `stopPropagation()`. Add `event.stopPropagation()` on the line after `preventDefault()`, and only `form true` is left.

The two methods block different things. Remove `preventDefault()` and keep only `stopPropagation()`, and the outer log disappears but the form still submits ([MDN preventDefault](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault), [MDN stopPropagation](https://developer.mozilla.org/en-US/docs/Web/API/Event/stopPropagation)).

![Two separate paths for default behavior and propagation — preventDefault cancels default form submission, while stopPropagation blocks event propagation toward the parent](./images/04-default-and-propagation.en.v3.png)

Because the listener is on the form’s `submit` and not the button’s `click`, pressing Enter in the input records the note too. Leave the input empty and the `required` check catches it first, so no `submit` event happens at all.

---

## Observation 5 — Removing a listener takes the same function

`removeEventListener` detaches a listener. It needs the event type and the very function you registered. The button below responds once and then detaches its own listener.

```html
<!doctype html>
<html lang="en">
  <meta charset="utf-8" />
  <title>Remove a listener</title>
  <button id="record" type="button">Record encounter</button>
  <p id="note" aria-live="polite">Waiting</p>

  <script>
    const button = document.querySelector("#record");
    const note = document.querySelector("#note");

    function recordEncounter() {
      note.textContent = "Recorded once";
      console.log("Recorded");
      button.removeEventListener("click", recordEncounter);
    }

    button.addEventListener("click", recordEncounter);
  </script>
</html>
```

Press it twice and `Recorded` still appears only once. The button can still be pressed, but there is no function left to call.

If a listener should run only once, passing `{ once: true }` as the third argument is shorter. The browser removes the listener after calling it ([MDN listener options](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener#once)).

An arrow function written directly inside the registration call is hard to remove later. Write `() => console.log("Recorded")` twice and you get two different functions, even though the text is identical, so passing the second one won’t detach the first. Before I knew this, I spent a good while grumbling that `removeEventListener` didn’t work. It doesn’t throw an error either, which made it more confusing. If you plan to remove a listener, give it a name, as with `recordEncounter`.

---

## Summary

When a click misbehaves, these are the places to look.

- It runs before anyone clicks: there is a `()` after the function in the registration.
- One click runs it several times: a parent has a listener too, or a newly created function was registered each time. Registering the same function again adds nothing.
- Submitting a form reloads the page: the `submit` listener has no `preventDefault()`.
- The listener won’t come off: the function passed in isn’t the one that was registered.
- The wrong element comes back: `target` and `currentTarget` are swapped.

---

## Codigdex note

Last week’s callback had a line in the code that called it, `formatter(name)`. Events have no such line. The first example only defines `recordEncounter` and registers it, and the browser makes the call when a click arrives. The receiver of the callback is now the browser. Knowing that, I can finally read the line I used to copy and paste.

I still don’t have a feel for when to use capturing. So far, the default has been enough.

The next specimen is NO.019 Promise Seer. I plan to look at how a Promise handles the success or failure of work that hasn’t finished yet.

Registered in Codigdex. **NO.018 Event Spark** — notifies code that an action such as a click occurred. The third slot in the JavaScript chapter is filled.

![NO.018 Event Spark registration card — JavaScript learning type, notification of actions such as clicks, and chapter progress 3/5](./images/05-event-spark-registration.en.v2.png)
