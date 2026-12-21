---
title: "Codigdex #04 — Functions: Naming Behavior"
description: "JavaScript, week 2. Observe function calls, inputs, return values, and callbacks."
tags: [javascript, codigdex, functions, return, callbacks]
date: 2026-12-21
status: published
---

# Codigdex #04 — Functions: Naming Behavior

![The second JavaScript observation — the explorer and Callback Fox record reusable behavior in the field guide](./images/thumbnail.en.png)

In the last observation, Script Spark helped me give values names. I recorded encounters with `encounterCount` and followed the connections made by `let` and `const`. This time, I want to give the behavior that works with those values a name too.

Suppose each encounter needs a note that adds `Encounter: ` before the specimen's name. The name changes, but the rule for making the note stays the same. Can I write that rule once and reuse it with different names?

At the second checkpoint, **Callback Fox** guards the **function** concept. Today I will separate defining behavior from running it, then follow the path from an input to a returned result.

![An encounter with Callback Fox, Lv.2 — the explorer holds a field guide before an orange fox with wings, glowing antennae, and a brace-shaped tail](./images/01-callback-fox-encounter.en.png)

---

## Specimen info

- Dex number: NO.017
- Name: Callback Fox
- Type: JavaScript learning type
- Trait: Performs reusable behavior from inputs
- Encounter rate: Very high, in calculations, note building, event handling, and more
- Risk: ⚠️⚠️ (easy to confuse definition with calling, or output with a return value)

---

## First impression

If a function is only a way to shorten several lines, a one-line function seems unnecessary. This time, I will read it as **giving behavior a name so it can run wherever needed**.

A name such as `makeEncounterNote` expresses an intention: make an encounter note. Code that uses it requests the behavior through its name and inputs; I can read the function body when I need to inspect the rule. Changing that rule changes what calls to the same function do.

Today's questions are these: When does it run? What does it receive and return? If I pass the function itself to another function, who calls it?

---

## Observation 1 — defining prepares behavior; calling runs it

Run the examples in the developer tools **Console** of a blank browser tab. Each JavaScript block is a separate experiment. Run the whole block at once, and reload the page before moving to another block or repeating one. Clearing console output does not reset previously declared names.

**Defining** a function describes its behavior. **Calling** it executes the body. Below, `function` starts a function declaration, `makeEncounterNote` is the name, and the braces contain the body.

```js
function makeEncounterNote(name) {
  return "Encounter: " + name;
}

console.log("Ready");
console.log(makeEncounterNote("Callback Fox"));
console.log(makeEncounterNote("Script Spark"));
// Ready
// Encounter: Callback Fox
// Encounter: Script Spark
```

The declaration alone does not run the note-building body. `Ready` appears first, and each `makeEncounterNote(...)` call runs the body. I have made two notes by applying one rule to different names.

The `name` in parentheses names an input, and `return` sends a result back to the caller. The next observation follows that connection more closely ([MDN functions guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)).

![Definition and call — defining the function prepares behavior; calling makeEncounterNote executes its body](./images/02-define-and-call.en.v2.png)

---

## Observation 2 — arguments fill parameter positions

An input name in the definition is a **parameter**; a value supplied in a call is an **argument**. In the first example, `name` is the parameter and `"Callback Fox"` is an argument. A parameter's name also does not need to match the name of the variable being passed: in the next example, the value of `currentCount` goes into the `count` position.

This time, I will calculate an encounter count. The first argument goes to `count`, and the second goes to `amount`.

```js
function addEncounters(count, amount = 1) {
  return count + amount;
}

let currentCount = 2;
const nextCount = addEncounters(currentCount, 3);

console.log(nextCount);
console.log(currentCount);
console.log(addEncounters(currentCount));
// 5
// 2
// 3
```

`addEncounters(currentCount, 3)` passes the value of `currentCount`, `2`, and the number `3`. The body calculates `2 + 3` and returns `5`, which becomes the value of `nextCount`. `currentCount` is a reassignable `let`, but this function does not reassign it, so its value stays `2`.

Not every input must be supplied. Here, `amount = 1` is a **default parameter**: it uses `1` when the second argument is omitted or is `undefined`. Without a default, an omitted argument leaves its parameter as `undefined`. A function does not automatically validate argument types or counts, so these examples supply numbers.

The diagram follows **pass inputs at the call → calculate in the body → use the return value at the call site**. Calculating inside a function does not automatically update an outer variable. However, a function that receives an object and changes its properties can make those changes visible to its caller. I will keep that separate from reassignment, as in last week's object example.

![Function input and return flow — pass 2 and 3 to count and amount in addEncounters, then bind the returned 5 to nextCount](./images/03-input-and-return.en.png)

---

## Observation 3 — console output is different from a return value

When a result appears in the console, it is tempting to assume the function returned it. But **output** displays a value for observation, while a **return** supplies a value that the calling code can use.

```js
function printEncounter(name) {
  console.log("Encounter: " + name);
}

function makeEncounterNote(name) {
  return "Encounter: " + name;
}

const printed = printEncounter("Callback Fox");
const note = makeEncounterNote("Callback Fox");

console.log(printed);
console.log(note);
// Encounter: Callback Fox
// undefined
// Encounter: Callback Fox
```

The first output comes from `console.log` inside `printEncounter`. That function reaches the end of its body without a `return`, so its return value is `undefined`. The name `printed` therefore holds `undefined` too.

By contrast, `makeEncounterNote` returns a string. I can keep that result as `note`, print it later, or pass it to another function. Separating display from value creation makes it easier to see where the result can be reused.

In a regular function, executing `return` ends that invocation. A bare `return;` also returns `undefined`. Start the returned expression on the same line as `return`: a line break immediately after that keyword can trigger automatic semicolon insertion and unexpectedly return `undefined` ([MDN return](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)).

Developer tools may separately display the last evaluated result. The output comments in these examples list only values printed by `console.log`.

![Output vs. return — printEncounter prints to the console and returns undefined, while makeEncounterNote returns a string bound to note](./images/04-output-vs-return.en.v2.png)

---

## Observation 4 — local names stay within their scope

Last week, names declared with `let` and `const` inside a block could not be read outside it. A function's parameters and local variables also have a scope in which their names can be used.

```js
const chapter = "JavaScript";

function makeChapterNote(name) {
  const note = chapter + ": " + name;
  return note;
}

const savedNote = makeChapterNote("Callback Fox");
console.log(savedNote);
console.log(note);
// JavaScript: Callback Fox
// ReferenceError at the last line
```

The function can read the outer `chapter`. In the opposite direction, trying to read the body's local `note` from outside produces a `ReferenceError`. This block deliberately observes that error at its last line; the exact message may vary by environment.

`return note` does not expose the local variable's name to the outside. It returns the value at that point, and the caller receives it under another name, `savedNote`. When I need a result outside a function, I will check **whether I received its return value**, rather than searching for an internal name.

---

## Observation 5 — a function is a value that can have a name

So far, I have used function declarations. Functions are also values in JavaScript: a function expression or arrow function can create one and assign it to a variable.

```js
const makeNote = function (name) {
  return "Encounter: " + name;
};

const makeShortNote = (name) => "Encounter: " + name;

const makeBlockNote = (name) => {
  return "Encounter: " + name;
};

console.log(makeNote("Callback Fox"));
console.log(makeShortNote("Callback Fox"));
console.log(makeBlockNote("Callback Fox"));
// Encounter: Callback Fox
// Encounter: Callback Fox
// Encounter: Callback Fox
```

Here, `function (name) { ... }` is a **function expression**, and the two functions using `=>` are **arrow functions**. Each creates a function value and binds it to a `const` name. They produce the same result in this example, but they become callable at different points. A function declaration works even when it is called above its definition. A function bound to `const` stays in last week's TDZ until its declaration line runs, so calling it earlier throws a `ReferenceError`. These examples therefore create them first and call them afterward.

When a single expression follows the arrow directly, its value is returned implicitly. A body in braces needs an explicit `return` to return a value. Adding braces while forgetting `return` can leave a function calculating an expression but returning `undefined`.

I will not treat arrows as interchangeable shorthand for every function. They have semantic differences, including the lack of their own `this`. Today's examples stay with small functions that use neither `this` nor methods ([MDN arrow functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions)).

---

## Observation 6 — pass a function, and the receiver can call it

If a function is a value, it can be passed to another function as an argument, just like a number or string. A function passed into another function to be called there is a **callback function**.

```js
function makeEncounterNote(name) {
  return "Encounter: " + name;
}

function recordEncounter(name, formatter) {
  console.log("Start");
  const note = formatter(name);
  console.log(note);
  console.log("End");
}

recordEncounter("Callback Fox", makeEncounterNote);
// Start
// Encounter: Callback Fox
// End
```

The last line has no parentheses after `makeEncounterNote`. It passes **the function value itself**, instead of calling it immediately and sending its result. The receiving parameter, `formatter`, calls that function inside the body as `formatter(name)`.

The order is therefore: print `Start` → call the callback to make a note → print the note → print `End`. A callback does not necessarily run asynchronously later. This callback runs synchronously, before the `recordEncounter` call finishes. Its timing depends on the behavior of the receiver ([MDN callback functions](https://developer.mozilla.org/en-US/docs/Glossary/Callback_function)).

I will distinguish reading the function value, `makeEncounterNote`, from obtaining its call result, `makeEncounterNote("Callback Fox")`. Passing the latter as `formatter` would pass a string in this example. Then `formatter(name)` would try to call that string as a function and produce a `TypeError`.

Callback Fox's name makes more sense now. A callback is not a special kind of function to build separately. The name describes **passing a function to a receiver that calls it**.

![Callback passing and calling — pass makeEncounterNote as formatter, then call formatter(name) synchronously inside recordEncounter](./images/05-callback-flow.en.png)

---

## Summary

- Defining a function prepares behavior; calling it executes the body.
- Parameters are input names in a definition; arguments are values passed in a call.
- A return value can be reused by the caller. Keep it separate from console output.
- Distinguish local names inside a function from the caller's names for returned values.
- Functions are values that can be assigned to variables or passed to other functions.
- Arrow expression bodies return implicitly; block bodies need `return` to return a value.
- Distinguish a function value from its call result. The callback's receiver determines when it runs.

---

## Codigdex note

The variable entry asked, “What value does this name refer to?” Functions add two questions: **Where is this behavior called? What value returns to that caller?**

I can follow that path when a value seen inside a function cannot be found outside, or a callback runs differently than expected. Separating reading a name, calling a function, and receiving its result gives even a short piece of code distinct roles.

The next observation is about events. With NO.018 Event Spark, I will explore how code learns that a click or input has occurred.

The second specimen joins Codigdex. **NO.017 Callback Fox** — performs reusable behavior from inputs. The JavaScript chapter has its second filled slot.

![NO.017 Callback Fox registration card — JavaScript learning type, performs reusable behavior from inputs, progress 2/5](./images/06-callback-fox-registration.en.png)
