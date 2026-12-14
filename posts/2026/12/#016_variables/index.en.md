---
title: "Codigdex #04 — First Encounter with JavaScript: Giving Values a Name"
description: "JavaScript, week 1. Observe variables, let and const by following names, values and reassignment."
tags: [javascript, codigdex, variables, let, const]
date: 2026-12-14
status: published
---

# Codigdex #04 — First Encounter with JavaScript: Giving Values a Name

![The first JavaScript observation — the explorer and Script Spark connect names to values](./images/thumbnail.en.png)

In the last observation, I followed the routes that keyboards and assistive technology take through a page. HTML gave the content meaning, and CSS made room to read it. Now I want to record the values that page might work with: a specimen's name, the number of encounters, and whether it has been registered.

A small **Script Spark** waits at the entrance to the JavaScript chapter. Its concept is the **variable**: giving a value a name so it can be used again. Before adding behavior to the page, I will follow what each name refers to inside the code.

![An encounter with Script Spark, Lv.1 — an orange winged creature with glowing antennae floats before the explorer's blank field guide](./images/01-script-spark-encounter.en.png)

---

## Specimen info

- Dex number: NO.016
- Name: Script Spark
- Type: JavaScript learning type
- Trait: Binds a value to a reusable name
- Encounter rate: Very high, wherever values are recorded or calculated
- Risk: ⚠️⚠️ (easy to confuse names with values, or reassignment with changes to contents)

---

## First impression

If I write `1` in several places to record an encounter count, I have to read the context each time to understand that number. A name such as `encounterCount` lets the following code refer to the same count.

A box holding a value can be a useful first picture of a variable. In this dex, though, I will record it as **a connection between a name and a value**. When objects enter the picture, different names can refer to the same object.

Today's questions are these: How do I create a name? How do I change the value connected to it? Where can I read that name, and what exactly can change?

---

## Observation 1 — declare, initialize, and read

To run the examples, open a blank browser tab and choose **Console** in the developer tools. Each JavaScript block in this article is a separate experiment. Run a whole block at once, and reload the page before moving to another block or running the same one again. Clearing the console output does not reset declarations. Some consoles allow redeclaration as a convenience; these examples do not depend on that behavior.

In the first line below, `let` is the declaration keyword, `encounterCount` is the name, and `1` is its initial value. Giving a variable its first value is called **initialization**.

```js
let encounterCount = 1;
console.log(encounterCount);
// 1
```

`console.log` prints a value to the console. A variable name without quotes reads its value. Putting quotes around it, as in `"encounterCount"`, produces a string containing the spelling of the name instead.

Here, `=` assigns the value on the right to the name on the left. It does not ask whether the two sides are equal, as a mathematical equation might. I will use `===` for comparison in a later observation.

Names follow a few rules. They can contain letters, digits, `$`, and `_`, but cannot start with a digit. They are case-sensitive, so `encounterCount` and `EncounterCount` are different names. Reserved words such as `const` and `if` cannot be used as names. It is not a rule, but names made of several words are commonly written in camelCase, capitalizing each word after the first, as in `encounterCount`.

![Variable declaration — let, encounterCount and 1 are separated, and the name encounterCount points to the number 1](./images/02-name-and-value.en.v3.png)

---

## Observation 2 — mark changes with let and const

Suppose I record the first encounter and then meet the specimen again. I need **reassignment**: connecting a new value to the same name.

```js
const specimenName = "Script Spark";
let encounterCount = 1;

encounterCount = encounterCount + 1;

console.log(specimenName);
console.log(encounterCount);
// Script Spark
// 2
```

Read `encounterCount = encounterCount + 1` from the right. Take the current value, `1`, add `1`, and connect the result, `2`, back to `encounterCount`. This does not create a new variable, so there is no second `let`.

- `let` allows a different value to be assigned later. Here, it marks the encounter count.
- `const` requires an initial value and prevents later reassignment. Here, it marks the specimen's name.

Neither allows the same name to be declared again in the same scope (Observation 4 looks at scope). I will start with `const` and use `let` where reassignment is needed, making those changes visible in the declarations. `var` also exists, but its scope rules differ, so it stays outside today's examples ([MDN let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let), [MDN const](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)).

![Reassignment flow — read encounterCount as 1, add 1, and connect the result 2 to the same name](./images/03-reassignment-flow.en.png)

Reassigning a `const` gets its own experiment. The next block deliberately produces an error.

```js
const dexNumber = "NO.016";
dexNumber = "NO.017";
// TypeError
```

A `TypeError` occurs at the reassignment line during execution. The exact message depends on the environment. Other observations placed later in the same script might not run after this error, so this example runs separately.

---

## Observation 3 — read the type of value too

Giving values names does not make them behave the same way in calculations. A small record helps distinguish strings, numbers, and booleans.

```js
const specimenName = "Script Spark";
const encounterCount = 2;
const registered = false;

console.log(typeof specimenName);
console.log(typeof encounterCount);
console.log(typeof registered);
console.log(encounterCount + 1);
console.log("2" + 1);
console.log(encounterCount === 2);
console.log(encounterCount === "2");
// string
// number
// boolean
// 3
// 21
// true
// false
```

`"Script Spark"` is a string, `2` is a number, and `false` is a boolean. Here, `typeof` returns the strings `"string"`, `"number"`, and `"boolean"`. JavaScript has other types too, and `typeof` alone cannot distinguish every kind of value in detail.

`encounterCount + 1` adds the numbers `2` and `1` and produces `3`. But in `"2" + 1`, one side is a string, so the number `1` is converted to the string `"1"` and the two strings join into `"21"`. Whether the console displays quotation marks depends on the tool. Similar appearances can hide different types: `"2"` is a string, while `2` is a number.

`===` compares equality without type conversion. The number `2` therefore equals the number `2`, but not the string `"2"`. For now, I will read it in terms of these basic types and leave object comparison for another observation ([MDN strict equality](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality)).

---

## Observation 4 — check where a name is visible

After choosing a name, I need to know where I can read it. **Scope** is the region where a name can be referenced. `let` and `const` have block scope.

```js
const chapter = "JavaScript";

{
  const fieldNote = "First encounter";
  console.log(chapter);
  console.log(fieldNote);
}

console.log(chapter);
console.log(fieldNote);
// JavaScript
// First encounter
// JavaScript
// ReferenceError at the last line
```

Inside the braces, I can read the outer `chapter`. But trying to read `fieldNote`, declared inside the block, from outside it produces a `ReferenceError`. This example reads both names after their declarations. Even inside the same block, reading a `let` or `const` variable before it has been initialized produces a `ReferenceError`. I need to keep in mind both where a name exists and when it is initialized.

When a value cannot be found, I will check both spelling and **the block where the name was declared**. Before adding more similar names, I can check whether the declaration belongs in the scope that needs it.

---

## Observation 5 — const fixes the connection

If `const` means that nothing can change, the next record looks puzzling. For a moment, I will meet an **object**, which groups related values. The name after a dot identifies a property of that object.

```js
const specimen = {
  name: "Script Spark",
  encounterCount: 1,
};

specimen.encounterCount = 2;
console.log(specimen.encounterCount);
// 2

specimen = { name: "Callback Fox", encounterCount: 1 };
// TypeError
```

`specimen.encounterCount = 2` changes a property inside the same object. `const` alone does not freeze that object, so this change is allowed. The later `specimen = ...` tries to connect the name to a new object and produces an error.

What stays fixed is the connection held by the name `specimen`. The object's entire contents have not become immutable. Distinguishing these operations makes both `const` and changes to values easier to read. Sharing and copying objects will get their own look later.

![What const fixes — changing encounterCount inside the same object is allowed, while reassigning specimen to a new object is blocked](./images/04-const-object.en.png)

---

## Summary

- A variable connects a name to a value so it can be reused.
- Names cannot start with a digit, are case-sensitive, and are usually written in camelCase.
- Declaration creates the name, initialization gives it a first value, and reassignment changes its value.
- Start with `const`, and use `let` for names that need reassignment.
- Distinguish the string `"2"` from the number `2`; read types alongside calculations and comparisons.
- Use `let` and `const` with their block scope and initialization time in mind.
- Separate the reassignment restriction of `const` from changes to an object's properties.

---

## Codigdex note

The HTML/CSS chapter gave a page its structure and paths for reading. The first JavaScript entry gives names to the values it might work with. Even a short line that adds one encounter has a sequence: read the current value, calculate, and assign again.

Script Spark leaves me with a simple question: **What value does this name refer to right now?** Returning to that question helps me follow small changes in the code.

The next observation is about functions. With NO.017 Callback Fox, I will explore reusable behavior that takes inputs.

The first specimen joins Codigdex. **NO.016 Script Spark** — binds a value to a reusable name. The JavaScript chapter has its first filled slot.

![NO.016 Script Spark registration card — JavaScript learning type, binds a value to a reusable name, progress 1/5](./images/05-script-spark-registration.en.png)
