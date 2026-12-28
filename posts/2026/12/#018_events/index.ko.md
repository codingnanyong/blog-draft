---
title: "코딩 도감 #04 — 이벤트, 일어난 일에 반응하다"
description: "JavaScript 3주차 — 이벤트 등록과 실행, 버블링과 기본 동작을 관찰한다."
tags: [javascript, 코딩도감, 이벤트, addEventListener, 버블링]
date: 2026-12-28
status: draft
---

# 코딩 도감 #04 — 이벤트, 일어난 일에 반응하다

![JavaScript 세 번째 관찰 — 탐험가와 이벤트 불꽃이 버튼에서 시작된 신호를 따라가는 표지](./images/thumbnail.png)

지난 관찰에서는 콜백 여우와 함께 동작에 이름을 붙였다. 함수 자체를 다른 함수에 건네고, 받는 쪽이 그 함수를 호출하는 길도 살폈다. 그런데 화면의 버튼을 누를 때마다 함수를 실행하려면, 그 동작을 누구에게 맡겨야 할까?

이번에는 ‘조우 기록’ 버튼을 하나 놓아 본다. 페이지를 열자마자 기록하는 대신, 버튼을 누른 순간에 기록 횟수가 늘어나게 만들고 싶다. 코드가 계속 버튼을 확인하며 기다려야 하는 걸까?

세 번째 길목의 **이벤트 불꽃**이 지키는 개념은 **이벤트**(event)다. 클릭이나 입력처럼 일어난 일을 알리는 신호와, 그 신호를 받았을 때 실행할 동작을 연결해 본다.

![이벤트 불꽃 Lv.3와 조우 — 탐험가가 도감을 들고 주황색 몸과 크림색 날개, 빛나는 더듬이를 가진 개체를 마주한다](./images/01-event-spark-encounter.v2.png)

---

## 개체 정보

- 도감 번호: NO.018
- 이름: 이벤트 불꽃
- 분류: JavaScript 학습형
- 특성: 클릭이나 입력처럼 발생한 동작을 코드에 알린다
- 출현 빈도: 매우 높음 (버튼, 입력창, 폼 등에서 만남)
- 위험도: ⚠️⚠️ (등록과 실행, 전파와 기본 동작을 혼동하기 쉽다)

---

## 처음 만났을 때의 인상

이벤트를 ‘클릭하면 실행하는 코드’라고만 읽으면 클릭이라는 사건과 실행할 함수가 한 덩어리로 보인다. 이번에는 세 부분으로 나누어 본다. **어디에서, 어떤 일이 생기면, 무슨 동작을 할까?**

버튼은 신호를 받을 대상이고, `"click"`은 관심 있는 이벤트의 종류이며, 함수는 그때 할 동작이다. 대상에 이 연결을 등록하면 브라우저가 이벤트를 전달할 때 함수를 호출한다. 그러니 내 코드가 버튼을 계속 확인할 필요는 없다. 이렇게 등록하는 함수를 이벤트 **리스너**라고 하고, 이벤트에 반응해 처리하는 역할에서 **핸들러**라고도 부른다. 오늘은 함수 리스너를 사용한다.

내가 직접 함수를 호출하는 코드와, 호출할 함수를 미리 등록하는 코드를 구분하는 것이 첫 관찰이다([MDN 이벤트 입문](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events)).

---

## 관찰 1 — 등록할 때는 함수 값을 건넨다

예제는 브라우저에서 실행한다. 아래 HTML 코드 블록은 각각 독립된 페이지다. 블록 하나를 UTF-8 파일 `events.html`로 저장해 브라우저에서 열고 개발자 도구의 **Console**도 연다. 다음 블록을 실험할 때는 파일 전체를 바꾸고 새로고침한다. JavaScript를 콘솔에 반복해서 붙이면 리스너가 추가되어 결과가 달라질 수 있다.

먼저 버튼 한 개와 기록을 보여 줄 문단을 만든다. **DOM**은 JavaScript에서 페이지의 요소를 찾아 읽거나 바꿀 수 있게 해 주는 구조다. `document.querySelector("#record")`는 `id="record"`인 요소를 찾고, `textContent`는 요소의 텍스트를 읽거나 바꾼다.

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

`addEventListener`의 첫 번째 인수는 이벤트 종류, 두 번째 인수는 실행할 함수다. 여기서는 `button`에서 `"click"` 이벤트가 전달될 때 `recordEncounter`를 호출하도록 등록했다. `"onclick"`이 아니라 `"click"`을 쓴다([MDN addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener)).

페이지를 열면 콘솔에는 `Ready`만 찍히고 문단은 `Encounters: 0`이다. 버튼을 한 번 누르면 `Encounters: 1`, 한 번 더 누르면 `Encounters: 2`가 된다. 등록하는 줄을 지날 때 함수 본문이 실행되는 것은 아니다.

지난주의 괄호 구분이 여기서 다시 나타난다. `recordEncounter`는 **함수 값**, `recordEncounter()`는 **지금 호출한 결과**다. 등록 줄을 `button.addEventListener("click", recordEncounter())`로 바꾸면 등록 전에 함수가 바로 실행된다. 이 예제에서는 횟수와 문단을 바꾼 뒤, 인수 없이 호출되어 `event`가 `undefined`이므로 `event.type`에서 `TypeError`가 난다. `addEventListener` 호출까지 완료되지 않고 `Ready`도 출력되지 않는다.

`<script>`를 버튼과 문단 뒤에 둔 것도 이유가 있다. 이 위치에서 실행하면 앞의 요소들이 이미 만들어져 있다. 대상을 만들기 전에 찾거나 선택자를 잘못 쓰면 `querySelector`가 `null`을 반환해, 그 값으로 `addEventListener`를 호출할 수 없다.

![이벤트 등록과 즉시 호출 비교 — recordEncounter는 함수 값을 전달하고 recordEncounter()는 지금 본문을 실행한다](./images/02-register-and-call.png)

---

## 관찰 2 — 이벤트 객체는 일어난 일의 정보를 담는다

첫 예제의 `event`는 브라우저가 리스너를 호출하면서 전달하는 **이벤트 객체**다. 이름이 꼭 `event`일 필요는 없다. 지난주 함수의 매개변수처럼 다른 이름을 붙여도 되지만, 여기서는 역할을 알아보기 쉽게 쓴다.

버튼 안의 **Record encounter 글자**를 클릭하고 콘솔의 세 줄을 확인한다.

- `event.type`: 이벤트 종류인 `click`.
- `event.target.tagName`: 이번 클릭의 대상 요소인 `SPAN`.
- `event.currentTarget.id`: 지금 실행 중인 리스너가 등록된 버튼의 ID인 `record`.

버튼 내부의 `<span>`을 눌렀으므로 `target`은 그 요소다. 리스너는 바깥의 `<button>`에 등록되어 있으므로 `currentTarget`은 버튼이다. 버튼의 여백을 클릭하면 `target.tagName`이 `BUTTON`일 수도 있다. **클릭한 위치와 리스너를 붙인 위치는 다를 수 있다.** 오늘은 Shadow DOM이 없는 일반 HTML 요소를 관찰한다.

`currentTarget`은 리스너가 실행되는 동안의 대상을 가리킨다. 나중에 콘솔에서 펼쳐 볼 객체 전체 대신, 예제처럼 그 순간의 문자열을 출력해 비교한다([MDN currentTarget](https://developer.mozilla.org/en-US/docs/Web/API/Event/currentTarget)).

지난주에는 내가 `formatter(name)`으로 콜백을 호출하면서 값을 건넸다. 이번에는 이벤트를 전달하는 쪽이 이벤트 객체를 인수로 건넨다. 직접 호출하는 코드가 보이지 않아도, 함수의 입력이 사라지는 것은 아니다.

---

## 관찰 3 — 같은 클릭이 부모의 리스너에도 도착한다

버튼에만 리스너를 붙일 수 있는 것은 아니다. 버튼을 감싼 영역에도 같은 이벤트의 리스너를 등록해 본다. 아래 블록으로 파일 전체를 바꾼 뒤, 다시 버튼의 글자를 클릭한다.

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

한 번 클릭했는데 두 줄이 출력된다.

```text
click SPAN record
click SPAN field
```

`click` 이벤트는 대상에서 조상 요소 쪽으로도 전파된다. 이 방향의 전파를 **버블링**(bubbling)이라고 한다. 두 개의 클릭이 생긴 것이 아니라, 같은 이벤트가 버튼과 바깥 영역의 리스너에 차례로 전달된 것이다. `target`은 `SPAN`으로 유지되고 `currentTarget`은 리스너가 실행되는 위치에 따라 바뀐다.

이벤트 전달에는 조상에서 대상 쪽으로 내려오는 **캡처링** 단계도 있다. 오늘은 세 번째 옵션을 생략한 기본 등록을 사용하므로 위 두 리스너는 버블링 쪽에서 실행된다. 모든 이벤트가 버블링하는 것은 아니며, 여기서는 버블링하는 `click`을 사용한다([MDN 이벤트 버블링](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling)).

![클릭 이벤트의 버블링 — span에서 시작해 button과 section으로 전달되며 target은 SPAN, currentTarget은 record에서 field로 바뀐다](./images/03-event-bubbling.png)

같은 코드를 둔 채 영역의 제목을 클릭하면 `click H1 field` 한 줄만 나온다. 제목은 버튼의 자식이 아니므로 이벤트가 버튼을 거쳐 가지 않는다. ‘주변의 리스너가 모두 실행된다’가 아니라 **이벤트가 지나가는 조상 경로**를 따라 실행된다고 읽는다.

---

## 관찰 4 — 기본 동작 취소와 전파 중단은 다르다

브라우저는 이벤트에 연결된 기본 동작도 제공한다. 링크를 누르면 이동하고, 폼을 제출하면 기본적으로 데이터를 전송하며 페이지를 이동하거나 새로 불러올 수 있다. 이벤트 리스너가 실행됐다는 이유만으로 이 동작이 없어지지는 않는다.

이번에는 이름을 적어 조우 기록을 남기는 폼을 만든다. 새 블록으로 파일 전체를 바꾸고, 입력창에 `Event Spark`를 적은 뒤 **Save note** 버튼을 누른다.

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

화면에는 `Encounter: Event Spark`, 콘솔에는 `form true`와 `field true`가 출력된다. `input.value`는 입력창의 현재 값이다. `preventDefault()`는 이 폼 제출의 기본 동작을 취소하므로, 기록을 표시한 페이지에 그대로 머문다. `defaultPrevented`는 취소되었는지를 보여 준다. 하지만 이벤트의 버블링은 계속되어 바깥 `field`의 리스너도 실행된다.

반면 `stopPropagation()`은 이벤트가 이후 경로의 다른 요소로 전파되는 것을 막는다. 위 폼 리스너의 `preventDefault()` **다음 줄에** `event.stopPropagation()`을 추가하면, 기본 동작을 취소한 상태로 바깥 영역의 로그도 막을 수 있다. 이때 콘솔에는 `form true`만 나온다.

- `preventDefault()`: 취소 가능한 이벤트의 기본 동작을 취소한다. 전파는 계속된다.
- `stopPropagation()`: 이후 경로로의 전파를 막는다. 기본 동작을 취소하지는 않는다.

둘을 서로 바꾸어 쓰지 않는다. `stopPropagation()`만 남기면 폼의 기본 제출 동작은 여전히 가능하다. 또 같은 요소에 등록된 다른 리스너까지 모두 멈추는 메서드는 아니다([MDN preventDefault](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault), [MDN stopPropagation](https://developer.mozilla.org/en-US/docs/Web/API/Event/stopPropagation)).

![기본 동작과 전파의 두 경로 — preventDefault는 폼 제출의 기본 동작을 취소하고 stopPropagation은 부모로 향하는 이벤트 전파를 막는다](./images/04-default-and-propagation.v2.png)

이 예제는 입력값이 있어 `required` 검증을 통과했을 때의 흐름이다. 빈 입력으로 제출하면 브라우저의 제약 검증이 먼저 막아 `submit` 이벤트가 발생하지 않는다. 버튼의 `click` 대신 폼의 `submit`을 처리하면, 이 예제에서 입력창의 Enter로 제출하는 경우도 같은 동작으로 연결할 수 있다.

---

## 관찰 5 — 연결한 동작을 해제할 때도 함수의 정체성이 중요하다

등록을 반복하면 의도하지 않은 동작이 겹칠 수 있다. 리스너를 직접 해제하려면 `removeEventListener`에 같은 이벤트 종류와 **등록했던 함수 값**을 전달한다. 캡처 옵션도 일치해야 한다.

아래는 ‘기록 버튼에 한 번 반응한 뒤 연결을 끊는’ 독립된 실험이다. 파일 전체를 바꾸고 기록 버튼을 두 번 누른다.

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

첫 클릭은 기록을 남기고 리스너를 해제한다. 두 번째 클릭에는 이 함수가 호출되지 않아 `Recorded`도 추가로 찍히지 않는다. 버튼 자체가 사라지거나 비활성화된 것은 아니다.

같은 일을 간단히 표현하려면 마지막 등록 줄에 세 번째 인수 `{ once: true }`를 주는 방법도 있다. 이 옵션은 해당 리스너가 한 번 호출되면 자동으로 해제한다([MDN 리스너 옵션](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener#once)).

함수 이름만 중요한 것은 아니다. 별도로 만든 `() => console.log("Recorded")` 두 개는 본문이 같아도 서로 다른 함수 값이다. 하나를 등록한 뒤 새 화살표 함수를 만들어 해제하려 해도 일치하지 않는다. 반대로 같은 대상에 같은 종류·함수·캡처 옵션으로 등록하면 동일한 리스너가 중복 추가되지는 않는다. **반복 등록인지, 새 함수 값을 매번 만드는지**를 나누어 확인한다.

---

## 정리

- 이벤트 연결은 대상, 이벤트 종류, 실행할 함수로 나누어 읽는다.
- `addEventListener("click", handler)`는 함수 값을 등록한다. `handler()`는 지금 호출한다.
- 이벤트 객체는 일어난 일의 정보를 담는다. `target`과 `currentTarget`은 다를 수 있다.
- 버블링하는 이벤트는 대상에서 조상 경로로 전파된다. 같은 클릭에 여러 리스너가 실행될 수 있다.
- `preventDefault()`는 기본 동작 취소, `stopPropagation()`은 전파 중단이다.
- 폼의 `submit`을 처리하면 버튼 클릭과 키보드 제출을 같은 흐름으로 다룰 수 있다.
- 해제할 때는 등록한 함수 값을 사용한다. 한 번만 반응하려면 `{ once: true }`도 살핀다.

---

## 도감 기록

함수 편에서는 ‘누가 이 동작을 호출할까?’를 물었다. 이벤트 편에서는 여기에 **어떤 일이 생겼고, 그 신호는 어느 길로 전달될까?**를 더한다.

버튼을 누르기 전에 실행된다면 함수 값과 호출 결과를 살피고, 한 번 눌렀는데 로그가 두 개라면 전파 경로와 등록한 리스너를 살핀다. 폼을 처리했는데 화면이 바뀐다면 기본 동작을 취소했는지 확인한다. 같은 ‘클릭 문제’도 질문을 나누면 확인할 지점이 달라진다.

다음 관찰은 Promise다. NO.019 프로미스 예언자와 함께 아직 끝나지 않은 작업의 완료와 실패를 표현하는 방법을 살펴볼 예정이다.

세 번째 개체를 코딩 도감에 등록한다. **NO.018 이벤트 불꽃** — 클릭이나 입력처럼 발생한 동작을 코드에 알린다. JavaScript 챕터의 세 번째 칸을 채웠다.

![NO.018 이벤트 불꽃 등록 카드 — JavaScript 학습형, 클릭이나 입력처럼 발생한 동작을 코드에 알리는 특성, 진행도 3/5](./images/05-event-spark-registration.png)
