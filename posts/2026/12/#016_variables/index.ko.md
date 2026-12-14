---
title: "코딩 도감 #04 — JavaScript 첫 조우, 값에 이름을 붙이다"
description: "JavaScript 1주차. 변수와 let·const로 값의 연결과 변화를 관찰한다."
tags: [javascript, 코딩도감, 변수, let, const]
date: 2026-12-14
status: published
---

# 코딩 도감 #04 — JavaScript 첫 조우, 값에 이름을 붙이다

![JavaScript 첫 관찰 — 탐험가와 스크립트 불꽃이 이름과 값을 연결하는 표지](./images/thumbnail.png)

지난 관찰에서는 같은 페이지에 키보드와 보조 기술로 닿는 길을 살폈다. HTML로 의미를 정하고 CSS로 읽을 자리를 마련했다면, 이제 그 페이지에서 다룰 값을 기록해 보고 싶다. 관찰한 개체의 이름, 만난 횟수, 등록 여부 같은 값들이다.

JavaScript 챕터의 첫 길목에는 작은 **스크립트 불꽃**이 기다린다. 불꽃이 지키는 개념은 **변수**(variable). 값에 이름을 붙여 다시 사용하는 일부터 시작한다. 오늘은 화면을 조작하는 기능에 앞서, 코드 안에서 이름이 어떤 값을 가리키는지 따라가 본다.

![스크립트 불꽃 Lv.1과 조우 — 빈 도감을 든 탐험가 앞에 날개와 빛나는 더듬이를 갖춘 주황색 개체가 떠 있다](./images/01-script-spark-encounter.png)

---

## 개체 정보

- 도감 번호: NO.016
- 이름: 스크립트 불꽃
- 분류: JavaScript 학습형
- 특성: 값을 이름에 연결해 재사용한다
- 출현 빈도: 매우 높음 (값을 기록하고 계산하는 곳에서 만남)
- 위험도: ⚠️⚠️ (이름과 값, 재할당과 내용 변경을 혼동하기 쉽다)

---

## 처음 만났을 때의 인상

관찰 횟수를 여러 곳에 `1`이라고 적으면, 그 숫자가 무엇을 뜻하는지 매번 문맥을 읽어야 한다. `encounterCount`라는 이름을 붙이면 다음 코드에서도 같은 관찰 횟수를 사용할 수 있다.

처음에는 변수를 값이 담긴 상자로 떠올려도 도움이 된다. 다만 이번 도감에는 **이름과 값의 연결**이라는 표현을 적어 둔다. 나중에 객체를 만나면 서로 다른 이름으로 같은 객체를 가리킬 수도 있기 때문이다.

오늘의 질문은 세 가지다. 이름은 어떻게 만들까? 연결된 값은 어떻게 바꿀까? 그 이름은 어디에서 읽을 수 있고, 무엇까지 바꿀 수 있을까?

---

## 관찰 1 — 선언하고, 값을 연결하고, 다시 읽는다

예제를 실행하려면 브라우저에서 빈 탭을 열고 개발자 도구의 **Console**을 선택한다. 이번 글의 각 JavaScript 코드 블록은 독립된 실험이다. 블록 전체를 한 번에 실행하고, 다른 블록으로 넘어가거나 같은 블록을 다시 실행할 때는 페이지를 새로고침한다. 콘솔 출력 지우기만으로 선언이 초기화되지는 않는다. 일부 콘솔은 재선언을 특별히 허용하기도 하지만, 예제는 그 동작에 기대지 않는다.

다음 한 줄에서 `let`은 변수를 선언하는 키워드, `encounterCount`는 이름, `1`은 처음 연결할 값이다. 선언하면서 처음 값을 정하는 것을 **초기화**라고 한다.

```js
let encounterCount = 1;
console.log(encounterCount);
// 1
```

`console.log`는 값을 콘솔에 출력한다. 변수 이름을 따옴표 없이 쓰면 연결된 값을 읽는다. `"encounterCount"`처럼 따옴표로 감싸면 이름의 철자 자체가 문자열 값이다.

여기서 `=`는 오른쪽 값을 왼쪽 이름에 할당한다. 수학의 등식처럼 양쪽이 같은지 묻는 기호로 읽지 않는다. 비교는 뒤의 관찰에서 `===`로 따로 살펴본다.

이름을 지을 때는 몇 가지 규칙이 있다. 문자, 숫자, `$`, `_`를 쓸 수 있지만 숫자로 시작할 수는 없다. 대소문자를 구분하므로 `encounterCount`와 `EncounterCount`는 서로 다른 이름이다. `const`나 `if` 같은 예약어는 이름으로 쓸 수 없다. 규칙은 아니지만, 두 단어 이상을 이을 때는 `encounterCount`처럼 두 번째 단어부터 첫 글자를 대문자로 쓰는 camelCase를 흔히 쓴다. 한글도 문자로 허용되지만 이름은 보통 영어 단어로 짓기 때문에, 이번 글의 코드도 이름과 문자열을 영어로 적는다.

![변수 선언 — let, encounterCount, 1을 구분하고 이름 encounterCount가 숫자 1을 가리키는 그림](./images/02-name-and-value.v3.png)

---

## 관찰 2 — let과 const로 변화의 자리를 표시한다

첫 조우를 기록하고 나서 한 번 더 만났다고 가정해 보자. 같은 이름에 새 값을 연결하는 **재할당**이 필요하다.

```js
const specimenName = "Script Spark";
let encounterCount = 1;

encounterCount = encounterCount + 1;

console.log(specimenName);
console.log(encounterCount);
// Script Spark
// 2
```

`encounterCount = encounterCount + 1`은 오른쪽부터 읽는다. 현재 값 `1`에 `1`을 더한 뒤, 결과 `2`를 다시 `encounterCount`에 연결한다. 새 변수를 만드는 일이 아니므로 `let`을 다시 붙이지 않는다.

- `let`: 나중에 다른 값을 재할당할 수 있다. 여기서는 만난 횟수에 썼다.
- `const`: 선언할 때 초기화해야 하며, 이후 다른 값을 재할당할 수 없다. 여기서는 개체 이름에 썼다.

둘 다 같은 스코프에서 같은 이름으로 다시 선언할 수 없다(스코프는 관찰 4에서 살펴본다). 우선 `const`로 쓰고, 재할당이 필요한 이름에 `let`을 쓰는 방식으로 변화의 자리를 표시해 본다. `var`도 있지만 스코프 규칙이 달라서 오늘의 예제에서는 사용하지 않는다([MDN let](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let), [MDN const](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)).

![재할당 흐름 — encounterCount의 현재 값 1을 읽고 1을 더해 결과 2를 같은 이름에 다시 연결한다](./images/03-reassignment-flow.png)

`const` 재할당은 별도 실험으로 확인한다. 다음 블록은 오류를 관찰하기 위한 코드다.

```js
const dexNumber = "NO.016";
dexNumber = "NO.017";
// TypeError
```

실행 중 재할당 줄에서 `TypeError`가 발생한다. 구체적인 오류 문구는 실행 환경마다 다를 수 있다. 같은 스크립트의 뒤에 다른 관찰 코드를 붙이면 이 오류 때문에 실행되지 않을 수 있으므로, 여기서는 따로 실행한다.

---

## 관찰 3 — 값의 종류도 함께 읽는다

이름만 붙였다고 모든 값이 같은 방식으로 계산되지는 않는다. 문자열, 숫자, 참·거짓을 작은 기록으로 구분해 본다.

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

`"Script Spark"`는 문자열, `2`는 숫자, `false`는 불리언 값이다. `typeof`는 여기서 각각 `"string"`, `"number"`, `"boolean"`이라는 문자열을 돌려준다. JavaScript에는 이 밖의 타입도 있으며, `typeof`만으로 모든 값을 세밀하게 구분할 수 있는 것은 아니다.

`encounterCount + 1`은 숫자 `2`와 `1`의 덧셈이라 `3`이다. 반면 `"2" + 1`은 한쪽이 문자열이므로 숫자 `1`도 문자열 `"1"`로 변환되고, 두 문자열이 이어진 `"21"`이 된다. 콘솔에 따옴표가 표시되는지는 도구마다 다를 수 있다. 모양이 비슷해도 따옴표 안의 `"2"`와 숫자 `2`는 다른 종류의 값이다.

`===`는 타입 변환 없이 동등성을 비교한다. 그래서 숫자 `2`는 숫자 `2`와 같지만 문자열 `"2"`와는 다르다. 지금은 이 기본 타입들을 기준으로 읽고, 객체의 비교는 별도 주제로 남긴다([MDN 엄격한 동등 비교](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality)).

---

## 관찰 4 — 이름이 보이는 범위를 확인한다

이름을 정했다면 그 이름을 어디에서 읽을 수 있는지도 확인해야 한다. **스코프**(scope)는 이름을 참조할 수 있는 범위다. `let`과 `const`는 블록 스코프를 갖는다.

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

중괄호 안에서는 바깥의 `chapter`를 읽을 수 있다. 하지만 블록 안에서 선언한 `fieldNote`를 바깥에서 읽으려 하면 `ReferenceError`가 발생한다. 이 예제는 두 이름 모두 선언한 뒤에 읽는다. 같은 블록 안이라도 `let`·`const` 변수가 초기화되기 전에 그 값을 읽으면 `ReferenceError`가 난다. 이름이 있는 범위뿐 아니라 초기화되는 시점도 함께 기억한다.

값을 못 찾았을 때는 철자뿐 아니라 **어느 블록에서 선언했는지**도 살펴본다. 비슷한 이름을 계속 새로 만드는 대신, 필요한 범위에 선언했는지 확인하는 습관을 남긴다.

---

## 관찰 5 — const가 고정하는 것은 연결이다

`const`로 만든 값은 전부 바뀌지 않는다고 생각하면 다음 기록이 낯설어진다. 이번에는 관련 값을 하나로 묶은 **객체**를 잠깐 만난다. 점 뒤의 이름은 객체의 속성이다.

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

`specimen.encounterCount = 2`는 같은 객체 안의 속성을 바꾼다. `const`만으로 객체가 얼어붙지는 않으므로 이 변경은 가능하다. 아래의 `specimen = ...`은 이름을 새 객체에 다시 연결하려 하므로 오류가 난다.

여기서 고정한 것은 `specimen`이라는 이름의 연결이다. 객체의 모든 내용을 불변으로 만든 것은 아니다. 이 차이를 구분하고 나면 `const`와 값의 변경을 좀 더 정확히 읽을 수 있다. 객체 공유와 복사는 이후에 따로 살펴본다.

![const의 범위 — specimen이 가리키는 같은 객체의 encounterCount 변경은 가능하고 새 객체로의 재할당은 막힌다](./images/04-const-object.png)

---

## 정리

- 변수는 값에 이름을 연결해 다시 사용하게 한다.
- 이름은 숫자로 시작할 수 없고 대소문자를 구분하며, 보통 camelCase로 짓는다.
- 선언은 이름을 만들고, 초기화는 첫 값을 정하고, 재할당은 연결된 값을 바꾼다.
- `const`를 출발점으로 삼고 재할당이 필요한 이름에는 `let`을 쓴다.
- 문자열 `"2"`와 숫자 `2`를 구분하고, 계산과 비교에서 값의 타입도 읽는다.
- `let`과 `const`는 선언된 블록과 초기화 시점을 고려해 사용한다.
- `const`의 재할당 금지와 객체 속성의 변경 가능 여부를 구분한다.

---

## 도감 기록

HTML/CSS 챕터에서 페이지의 구조와 읽는 길을 마련했다면, JavaScript의 첫 칸에는 그 안에서 다룰 값의 이름을 적는다. 만난 횟수를 하나 늘리는 짧은 줄에도 현재 값을 읽고, 계산하고, 다시 연결하는 순서가 있다.

오늘 스크립트 불꽃에게서 남긴 질문은 간단하다. **이 이름은 지금 어떤 값을 가리키고 있을까?** 값이 달라졌을 때 이 질문으로 돌아와 보면 코드의 작은 변화도 따라갈 수 있다.

다음 관찰은 함수다. NO.017 콜백 여우와 함께 입력을 받아 재사용 가능한 동작을 수행하는 방법을 살펴볼 예정이다.

첫 번째 개체를 코딩 도감에 등록한다. **NO.016 스크립트 불꽃** — 값을 이름에 연결해 재사용한다. JavaScript 챕터의 첫 칸을 채웠다.

![NO.016 스크립트 불꽃 등록 카드 — JavaScript 학습형, 값을 이름에 연결해 재사용하는 특성, 진행도 1/5](./images/05-script-spark-registration.png)
