---
title: "Codigdex #04 — Events: Responding to What Happens"
description: "JavaScript week 3 — observing listener registration, event bubbling, and default behavior."
tags: [javascript, codigdex, events, addEventListener, bubbling]
date: 2026-12-28
status: draft
---

# Codigdex #04 — Events: Responding to What Happens

![Third JavaScript observation — the explorer and Event Spark follow a signal starting from a button](./images/thumbnail.en.png)

In the previous observation, Callback Fox helped me give behavior a name. I also followed how a function can receive another function and call it. But who should call that function whenever someone presses a button on a page?

This time, I want to add a “Record encounter” button. Rather than recording an encounter as soon as the page opens, I want the count to increase when the button is pressed. Does my code have to keep checking the button while it waits?

At the third checkpoint, **Event Spark** guards the concept of an **event**. I will connect a signal that something happened, such as a click or input, to the behavior that should respond.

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

If I read events as simply “code that runs on a click,” the click and the function blur together. This time, I separate three questions: **Where am I listening, what happens there, and which behavior should respond?**

The button is the target I register with, `"click"` is the event type I care about, and a function describes what to do. Once that connection is registered, the browser calls the function when it delivers the event, so my code does not have to keep checking the button. The registered function is an event **listener**; when describing its role in responding to the event, it is also called a **handler**. Today I use function listeners.

My first observation separates code that calls a function directly from code that registers a function to be called ([MDN introduction to events](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events)).

---

## Observation 1 — Pass the function value when registering

These examples run in a browser. Each HTML block is a separate page. Save one block as a UTF-8 file named `events.html`, open it in a browser, and open the developer tools **Console**. To try the next block, replace the entire file and reload. Repeatedly pasting JavaScript into the console can add listeners and change the results.

First, I create a button and a paragraph for the record. The **DOM** is the structure that lets JavaScript find, read, and change elements on a page. `document.querySelector("#record")` finds the element with `id="record"`, and `textContent` reads or changes an element’s text.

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

The first argument to `addEventListener` is the event type; the second is the function to run. Here, I register `recordEncounter` to be called when a `"click"` event is delivered to `button`. The type is `"click"`, not `"onclick"` ([MDN addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener)).

When the page opens, the console shows only `Ready` and the paragraph says `Encounters: 0`. Pressing the button once changes it to `Encounters: 1`; pressing it again changes it to `Encounters: 2`. Passing through the registration line does not execute the function body.

Last week’s parentheses matter again. `recordEncounter` is the **function value**; `recordEncounter()` is the **result of calling it now**. Replacing the registration line with `button.addEventListener("click", recordEncounter())` calls the function before registration. In this example, it changes the count and paragraph, then throws a `TypeError` at `event.type`: the call supplied no argument, so `event` is `undefined`. The `addEventListener` call never completes, and `Ready` is not printed either.

There is also a reason `<script>` comes after the button and paragraph. Those elements already exist when the script runs. Looking for an element before it is created, or using the wrong selector, can make `querySelector` return `null`; I cannot call `addEventListener` on that value.

![Listener registration versus immediate invocation — recordEncounter passes the function value, while recordEncounter() runs the body now](./images/02-register-and-call.en.png)

---

## Observation 2 — The event object describes what happened

In the first example, `event` is the **event object** the browser passes when it calls the listener. The parameter does not have to be named `event`. Like last week’s function parameters, it could have another name; this one makes its role easy to recognize.

Click the **Record encounter text** inside the button and check the three console lines.

- `event.type`: `click`, the event type.
- `event.target.tagName`: `SPAN`, the target element of this click.
- `event.currentTarget.id`: `record`, the ID of the button whose listener is currently running.

Because I clicked the `<span>` inside the button, that element is the `target`. The listener is registered on the surrounding `<button>`, so the button is the `currentTarget`. Clicking the button’s padding may instead give `BUTTON` for `target.tagName`. **The element clicked and the element with the listener can differ.** Today’s examples use ordinary HTML without Shadow DOM.

`currentTarget` identifies the listener’s target while the listener is running. Rather than logging the whole object and expanding it later, I print the string values at that moment ([MDN currentTarget](https://developer.mozilla.org/en-US/docs/Web/API/Event/currentTarget)).

Last week, I passed a value by calling `formatter(name)` myself. This time, the event delivery mechanism passes an event object as the argument. The function still receives input, even though I do not write the call directly.

---

## Observation 3 — The same click also reaches a parent’s listener

A listener can be registered on the area surrounding a button too. I will listen for the same event on both elements. Replace the entire file with this block, then click the button’s text again.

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

One click produces two lines.

```text
click SPAN record
click SPAN field
```

The `click` event also propagates from its target toward its ancestors. Propagation in this direction is called **bubbling**. Two clicks have not occurred; the same event reaches the button’s listener and then the surrounding area’s listener. The `target` stays `SPAN`, while `currentTarget` changes with the location of the listener that is running.

Event delivery also has a **capturing** phase that travels from ancestors toward the target. Today I omit the third option and use the default registration, so these two listeners run during bubbling. Not every event bubbles; this example uses `click`, which does ([MDN event bubbling](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling)).

![Click event bubbling — delivery travels from span through button to section; target stays SPAN while currentTarget changes from record to field](./images/03-event-bubbling.en.png)

With the same code, clicking the area’s heading produces only `click H1 field`. The heading is not a child of the button, so the event does not pass through the button. Listeners run along **the event’s ancestor path**, rather than on every nearby element.

---

## Observation 4 — Canceling default behavior differs from stopping propagation

The browser also provides default behavior associated with events. A link navigates when activated; submitting a form normally sends data and may navigate or reload the page. Running an event listener does not automatically remove that behavior.

This time, I create a form for recording an encounter by name. Replace the entire file with this block, enter `Event Spark`, and press **Save note**.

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

The page shows `Encounter: Event Spark`, and the console prints `form true` followed by `field true`. `input.value` holds the input field’s current value. `preventDefault()` cancels the form submission’s default behavior, so the page showing the record stays in place. `defaultPrevented` indicates that cancellation. Bubbling still continues, so the surrounding `field` listener runs too.

By contrast, `stopPropagation()` prevents the event from propagating to other elements later along its path. Add `event.stopPropagation()` **after** `preventDefault()` in the form listener above to keep default behavior canceled and also prevent the outer area’s log. The console then shows only `form true`.

- `preventDefault()`: cancels a cancelable event’s default behavior. Propagation continues.
- `stopPropagation()`: stops further propagation along the path. It does not cancel default behavior.

These methods are not interchangeable. Keeping only `stopPropagation()` still allows the form’s default submission behavior. It also does not stop every other listener registered on the same element ([MDN preventDefault](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault), [MDN stopPropagation](https://developer.mozilla.org/en-US/docs/Web/API/Event/stopPropagation)).

![Two separate paths for default behavior and propagation — preventDefault cancels default form submission, while stopPropagation blocks event propagation toward the parent](./images/04-default-and-propagation.en.v2.png)

This flow assumes the input has a value and passes `required` validation. Submitting an empty input is blocked first by the browser’s constraint validation, so no `submit` event fires. Handling the form’s `submit` rather than the button’s `click` also connects submission with Enter in this input to the same behavior.

---

## Observation 5 — Removing a connection also depends on function identity

Repeated registration can make unintended behavior overlap. To remove a listener directly, pass the same event type and **the function value originally registered** to `removeEventListener`. The capture option must also match.

This independent experiment responds to the record button once, then disconnects its listener. Replace the entire file and press the button twice.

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

The first click records the encounter and removes the listener. The second click does not call this function, so it does not print another `Recorded`. The button itself has not disappeared or become disabled.

Another concise way to express this is to pass `{ once: true }` as the third argument on the final registration line. This option automatically removes the listener after it is invoked once ([MDN listener options](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener#once)).

The function’s name alone is not what matters. Two separately created `() => console.log("Recorded")` functions are different values even if their bodies match. Registering one and creating a new arrow function for removal does not match the original. Conversely, registering the same event type, function, and capture option on the same target does not add that listener twice. I check separately whether code is **registering the same listener again or creating a new function each time**.

---

## Summary

- Read an event connection as a target, an event type, and a function to run.
- `addEventListener("click", handler)` registers a function value. `handler()` calls it now.
- The event object describes what happened. `target` and `currentTarget` can differ.
- A bubbling event propagates from its target toward its ancestors. One click can invoke several listeners.
- `preventDefault()` cancels default behavior; `stopPropagation()` stops propagation.
- Handling a form’s `submit` connects button and keyboard submission to the same flow.
- Use the registered function value when removing a listener. Consider `{ once: true }` for a single response.

---

## Codigdex note

The function observation asked, “Who calls this behavior?” Events add another question: **What happened, and which path does its signal follow?**

If behavior runs before a button is pressed, I inspect the function value and the call result. If one press produces two logs, I inspect the propagation path and registered listeners. If handling a form still changes the page, I check whether default behavior was canceled. Separating those questions gives each “click problem” a more specific place to investigate.

The next observation is about Promises. With NO.019 Promise Seer, I plan to examine how to represent the completion or failure of work that has not finished yet.

Registered in Codigdex. **NO.018 Event Spark** — notifies code that an action such as a click occurred. The third slot in the JavaScript chapter is filled.

![NO.018 Event Spark registration card — JavaScript learning type, notification of actions such as clicks, and chapter progress 3/5](./images/05-event-spark-registration.en.png)
