---
title: "코딩 도감 #04 — 함수, 동작에 이름을 붙이다"
description: "JavaScript 2주차. 함수의 호출, 입력과 반환, 콜백을 관찰한다."
tags: [javascript, 코딩도감, 함수, return, 콜백]
date: 2026-12-21
status: published
---

# 코딩 도감 #04 — 함수, 동작에 이름을 붙이다

![JavaScript 두 번째 관찰 — 탐험가와 콜백 여우가 재사용할 동작을 도감에 기록하는 표지](./images/thumbnail.v2.png)

지난 관찰에서는 스크립트 불꽃과 함께 값에 이름을 붙였다. `encounterCount`로 만난 횟수를 기록하고, `let`과 `const`로 값의 연결을 살폈다. 이번에는 그 값을 다루는 동작에도 이름을 붙여 보고 싶다.

개체를 만날 때마다 이름 앞에 `Encounter: `를 붙인 기록을 만든다고 가정해 보자. 개체 이름만 달라질 뿐, 기록을 만드는 규칙은 같다. 이 규칙을 한 번 적어 두고 다른 이름으로 다시 사용할 수 있을까?

두 번째 길목에서 만난 **콜백 여우**가 지키는 개념은 **함수**(function)다. 오늘은 동작을 정의하는 일과 실제로 실행하는 일을 나누고, 입력이 들어가 결과가 돌아오는 길을 따라가 본다.

![콜백 여우 Lv.2와 조우 — 탐험가가 도감을 들고 날개와 빛나는 더듬이, 중괄호 모양 꼬리를 가진 주황색 여우를 마주한다](./images/01-callback-fox-encounter.png)

---

## 개체 정보

- 도감 번호: NO.017
- 이름: 콜백 여우
- 분류: JavaScript 학습형
- 특성: 입력을 받아 재사용 가능한 동작을 수행한다
- 출현 빈도: 매우 높음 (계산, 기록 만들기, 이벤트 처리 등에서 만남)
- 위험도: ⚠️⚠️ (정의와 호출, 출력과 반환을 혼동하기 쉽다)

---

## 처음 만났을 때의 인상

함수를 ‘여러 줄을 짧게 줄이는 문법’으로만 보면 한 줄짜리 함수를 만들 이유가 잘 보이지 않는다. 이번에는 **동작에 이름을 붙여, 필요한 곳에서 실행하는 방법**으로 읽어 본다.

예를 들어 `makeEncounterNote`라는 이름에는 ‘조우 기록을 만든다’는 의도가 담긴다. 사용하는 쪽에서는 이름과 입력을 보고 동작을 요청하고, 규칙을 확인할 때는 함수 본문을 읽는다. 규칙이 바뀌면 같은 함수를 호출하는 곳들이 새 규칙을 사용하게 된다.

오늘의 질문은 세 가지다. 언제 실행될까? 어떤 값을 받아 무엇을 돌려줄까? 함수 자체를 다른 함수에 건네면 누가 실행할까?

---

## 관찰 1 — 정의는 동작을 준비하고, 호출은 실행한다

예제는 빈 브라우저 탭의 개발자 도구 **Console**에서 실행한다. 각 JavaScript 코드 블록은 독립된 실험이다. 블록 전체를 한 번에 실행하고, 다음 블록으로 넘어가거나 같은 블록을 다시 실행하기 전에는 페이지를 새로고침한다. 콘솔 출력만 지워서는 앞서 선언한 이름이 초기화되지 않는다.

함수를 **정의**할 때는 어떤 동작을 할지 적는다. 그 함수를 **호출**할 때 본문이 실행된다. 다음 예제에서 `function`은 함수 선언을 시작하고, `makeEncounterNote`는 함수 이름이다. 중괄호 안이 본문이다.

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

함수 선언만으로 본문의 기록 만들기가 실행되지는 않는다. 먼저 `Ready`가 출력되고, `makeEncounterNote(...)`를 호출할 때마다 본문이 실행된다. 같은 규칙에 이름만 바꿔 넣어 두 기록을 만들었다.

괄호 안의 `name`은 입력받을 값에 붙이는 이름이고, `return`은 결과를 호출한 쪽에 돌려주는 문장이다. 다음 관찰에서 둘 사이의 연결을 더 자세히 본다([MDN 함수 가이드](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions)).

![정의와 호출 비교 — 함수 정의는 동작을 준비하고 makeEncounterNote 호출은 본문을 실행한다](./images/02-define-and-call.png)

---

## 관찰 2 — 매개변수 자리에 인수가 들어간다

함수 정의에 적은 입력 이름은 **매개변수**(parameter), 호출할 때 전달하는 값은 **인수**(argument)다. 첫 예제에서는 `name`이 매개변수이고 `"Callback Fox"`가 인수다. 매개변수 이름과 전달하는 변수 이름이 같을 필요는 없다. 아래 예제에서는 `currentCount`의 값이 `count`라는 입력 자리로 들어간다.

이번에는 관찰 횟수를 계산해 본다. 첫 번째 인수는 `count`, 두 번째 인수는 `amount`에 전달된다.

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

`addEncounters(currentCount, 3)`은 `currentCount`의 값 `2`와 숫자 `3`을 전달한다. 본문은 `2 + 3`을 계산해 `5`를 반환하고, 그 값이 `nextCount`에 연결된다. `currentCount`는 재할당할 수 있는 `let`이지만, 이 함수는 바깥의 `currentCount`를 재할당하지 않으므로 값은 그대로 `2`다.

입력이 항상 필요한 것은 아니다. 이 예제의 `amount = 1`은 **기본 매개변수**다. 두 번째 인수를 생략하거나 `undefined`를 전달하면 `1`을 사용한다. 기본값 없이 인수를 생략하면 해당 매개변수는 `undefined`가 된다. 함수라고 해서 입력 타입이나 개수를 자동으로 검사하는 것은 아니므로, 여기서는 숫자를 전달한다.

그림의 길은 **호출에서 입력 전달 → 본문 계산 → 반환값을 호출한 곳에서 사용**이다. 함수 안에서 계산했다는 이유만으로 바깥 변수가 저절로 바뀌지는 않는다. 다만 객체를 전달하고 그 속성을 바꾸는 함수라면 호출한 쪽에서도 그 변경이 보일 수 있다. 지난주에 본 객체 속성 변경과 구분해 둔다.

![함수의 입력과 반환 흐름 — addEncounters에 2와 3을 전달해 count와 amount로 계산하고 반환값 5를 nextCount에 연결한다](./images/03-input-and-return.v2.png)

---

## 관찰 3 — 콘솔에 보인 값과 반환값은 다르다

결과가 콘솔에 보이면 함수가 그 값을 돌려줬다고 생각하기 쉽다. 하지만 **출력**은 관찰용 화면에 값을 보여 주는 동작이고, **반환**은 호출한 코드가 사용할 값을 돌려주는 일이다.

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

첫 번째 출력은 `printEncounter` 안의 `console.log`에서 나온다. 이 함수는 `return` 없이 본문 끝에 도달하므로 반환값은 `undefined`다. 따라서 `printed`에도 `undefined`가 연결된다.

반면 `makeEncounterNote`는 문자열을 반환한다. 그 결과를 `note`로 받아 두었다가 출력하거나 다른 함수에 전달할 수 있다. 화면에 보여 주는 동작과 값을 만드는 동작을 나누니, 결과를 어디에서 다시 쓸 수 있는지가 보인다.

일반 함수에서 `return`을 실행하면 그 호출의 함수 실행이 끝난다. `return;`처럼 값 없이 반환해도 반환값은 `undefined`다. 반환할 식은 `return`과 같은 줄에서 시작한다. `return` 바로 뒤에서 줄을 바꾸면 자동 세미콜론 삽입 때문에 의도와 다르게 `undefined`를 반환할 수 있다([MDN return](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/return)).

개발자 도구가 마지막 평가 결과를 별도로 표시하기도 한다. 코드 주석의 출력 목록은 `console.log`로 찍은 값만 가리킨다.

![출력과 반환 비교 — printEncounter는 콘솔에 출력하고 undefined를 반환하며, makeEncounterNote는 문자열을 반환해 note에 연결된다](./images/04-output-vs-return.v2.png)

---

## 관찰 4 — 함수 안의 이름은 그 안에서 찾는다

지난주에는 블록 안에서 선언한 `let`과 `const`를 바깥에서 읽을 수 없었다. 함수의 매개변수와 본문에서 선언한 지역 변수에도 이름을 사용할 수 있는 범위가 있다.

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

함수 안에서는 바깥의 `chapter`를 읽을 수 있다. 반대로 함수 본문에서 선언한 `note`를 바깥에서 읽으려 하면 `ReferenceError`가 발생한다. 이 블록은 마지막 줄의 오류를 관찰하는 실험이며, 오류 문구는 환경에 따라 다를 수 있다.

`return note`는 지역 변수 이름을 바깥으로 공개하는 일이 아니다. 그 시점의 값을 돌려주며, 바깥에서는 `savedNote`라는 다른 이름으로 받는다. 결과를 꺼내 쓰고 싶다면 함수 내부 이름을 직접 찾는 대신 **반환값을 받았는지** 확인한다.

---

## 관찰 5 — 함수도 이름에 연결할 수 있는 값이다

지금까지는 함수 선언을 썼다. JavaScript에서는 함수도 값이므로, 함수 표현식이나 화살표 함수로 만들어 변수에 연결할 수 있다.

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

`function (name) { ... }`는 여기서 **함수 표현식**이고, `=>`를 쓴 두 함수는 **화살표 함수**다. 셋 모두 함수 값을 만든 뒤 `const` 이름에 연결했다. 이번 예제에서는 같은 결과를 내지만, 호출할 수 있는 시점은 다르다. 함수 선언은 코드에서 정의보다 위에서 호출해도 동작한다. 반면 `const`에 연결한 함수는 지난주에 본 TDZ 때문에 선언 줄보다 먼저 호출하면 `ReferenceError`가 발생한다. 그래서 예제에서는 먼저 만들고 나중에 호출한다.

화살표 오른쪽에 식 하나를 바로 쓰면 그 식의 값이 반환된다. 중괄호로 본문을 쓰면 값을 돌려줄 때 `return`을 명시해야 한다. 중괄호를 추가하고 `return`을 빠뜨리면 계산만 하고 `undefined`를 반환할 수 있다.

화살표 함수를 모든 함수의 짧은 대체 문법으로 외우지는 않는다. 자기 자신의 `this`가 없는 등 의미 차이가 있다. 오늘은 `this`나 메서드를 사용하지 않는 작은 함수로 범위를 한정한다([MDN 화살표 함수](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions)).

---

## 관찰 6 — 함수를 건네면, 받는 쪽이 호출할 수 있다

함수가 값이라면 숫자나 문자열처럼 다른 함수의 인수로 전달할 수도 있다. 다른 함수에 전달되어 그 함수에서 호출되는 함수를 **콜백 함수**라고 한다.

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

마지막 줄은 `makeEncounterNote` 뒤에 괄호를 붙이지 않는다. 지금 실행해 결과를 보내는 대신, **함수 값 자체를 전달**한다. 그 값을 받은 매개변수 `formatter`가 본문에서 `formatter(name)`으로 함수를 호출한다.

따라서 순서는 `Start` 출력 → 콜백 호출로 기록 만들기 → 기록 출력 → `End` 출력이다. 콜백을 쓴다고 반드시 나중에 비동기로 실행되는 것은 아니다. 이 예제의 콜백은 `recordEncounter` 호출이 끝나기 전에 동기적으로 실행된다. 실행 시점은 전달받은 쪽의 동작에 달려 있다([MDN 콜백 함수](https://developer.mozilla.org/en-US/docs/Glossary/Callback_function)).

함수 자체를 읽는 `makeEncounterNote`와 호출 결과를 얻는 `makeEncounterNote("Callback Fox")`를 구분해 둔다. 후자를 `formatter` 자리에 전달하면 이 예제에서는 문자열이 전달된다. 그러면 본문의 `formatter(name)`에서 문자열을 함수처럼 호출하려다 `TypeError`가 발생한다.

콜백 여우의 이름을 이제 조금 이해할 수 있다. 콜백은 따로 만드는 특별한 종류의 함수가 아니다. **함수를 전달하고, 받는 쪽에서 호출하도록 쓰는 관계**를 가리키는 이름이다.

![콜백 전달과 호출 — makeEncounterNote 함수 값을 formatter로 전달하고 recordEncounter 본문에서 formatter(name)을 동기적으로 호출한다](./images/05-callback-flow.png)

---

## 정리

- 함수 정의는 동작을 준비하고, 호출은 본문을 실행한다.
- 매개변수는 정의의 입력 이름이고, 인수는 호출할 때 전달하는 값이다.
- 반환값은 호출한 코드에서 다시 사용할 수 있다. 콘솔 출력과 구분한다.
- 함수 안의 지역 이름과 바깥에서 반환값을 받는 이름을 구분한다.
- 함수도 값이다. 변수에 연결하거나 다른 함수에 전달할 수 있다.
- 화살표 함수의 식 본문은 암시적으로 반환하고, 블록 본문은 값 반환에 `return`이 필요하다.
- 함수 값과 호출 결과를 구분한다. 콜백의 실행 시점은 받는 쪽이 정한다.

---

## 도감 기록

변수 편에서는 ‘이 이름은 어떤 값을 가리킬까?’를 물었다. 함수 편에서는 여기에 두 질문이 더해진다. **이 동작은 어디에서 호출될까? 호출한 곳에는 어떤 값이 돌아올까?**

함수 안에서 본 값을 바깥에서 찾지 못할 때도, 콜백이 예상과 다르게 실행될 때도 이 길을 따라가 본다. 이름을 읽는 것, 함수를 호출하는 것, 반환값을 받는 것을 나누어 보니 짧은 코드 안에서도 역할이 구분된다.

다음 관찰은 이벤트다. NO.018 이벤트 불꽃과 함께 클릭이나 입력이 발생했다는 사실을 코드에 알리는 방법을 살펴볼 예정이다.

두 번째 개체를 코딩 도감에 등록한다. **NO.017 콜백 여우** — 입력을 받아 재사용 가능한 동작을 수행한다. JavaScript 챕터의 두 번째 칸을 채웠다.

![NO.017 콜백 여우 등록 카드 — JavaScript 학습형, 입력을 받아 재사용 가능한 동작을 수행하는 특성, 진행도 2/5](./images/06-callback-fox-registration.png)
