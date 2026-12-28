---
title: "코딩 도감 #04 — 이벤트, 일어난 일에 반응하다"
description: "JavaScript 3주차 — 이벤트 등록과 실행, 버블링과 기본 동작을 관찰한다."
tags: [javascript, 코딩도감, 이벤트, addEventListener, 버블링]
date: 2026-12-28
status: published
---

# 코딩 도감 #04 — 이벤트, 일어난 일에 반응하다

![JavaScript 세 번째 관찰 — 탐험가와 이벤트 불꽃이 버튼에서 시작된 신호를 따라가는 표지](./images/thumbnail.v2.png)

지난주에는 함수를 다른 함수에 건네고, 받은 쪽이 그 함수를 호출하는 콜백까지 봤다. 그때는 호출하는 줄도 직접 썼다. 그런데 버튼은 언제 눌릴지 알 수 없다. 누를 때마다 함수를 실행하려면 코드가 계속 버튼을 지켜보고 있어야 할까?

세 번째 길목에는 **이벤트 불꽃**이 있다. 이 개체가 지키는 개념은 **이벤트**(event), 클릭이나 입력 같은 일이 생겼다고 알려 주는 신호다. 누를 때마다 횟수가 올라가는 ‘조우 기록’ 버튼을 만들면서 이 신호를 따라가 본다.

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

버튼에 처음 클릭을 붙일 때는 이런 게 헷갈렸다.

- 함수를 만들어 놨는데 왜 눌러도 아무 일이 없지?
- 괄호를 붙였더니 왜 누르기도 전에 실행되지?
- 한 번 눌렀는데 로그가 왜 두 줄이지…?

그때는 검색해서 나온 `addEventListener` 한 줄을 복사해 붙이고, 돌아가면 그냥 넘어갔다. 함수를 누가 부르는지는 생각해 본 적이 없었다.

알고 보니 버튼을 지켜볼 필요가 없었다. “이 버튼에서 클릭이 생기면 이 함수를 불러 줘”라고 브라우저에 미리 맡겨 두면 된다. 그래서 코드에는 버튼, `"click"`이라는 이벤트 종류, 실행할 함수가 함께 나온다.

이렇게 맡겨 둔 함수를 이벤트 **리스너**라고 한다. **핸들러**라고도 많이 부르는데, 이 글에서는 같은 뜻으로 봐도 된다([MDN 이벤트 입문](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Events)).

---

## 관찰 1 — 등록할 때는 함수 값을 건넨다

아래 HTML 코드는 블록 하나가 페이지 하나다. `events.html`로 저장해 브라우저에서 열고, 개발자 도구의 Console도 같이 띄운다. 다음 예제로 넘어갈 때는 파일 내용을 통째로 바꾸고 새로고침하면 된다. 콘솔에 코드를 여러 번 붙여 넣으면 리스너가 쌓여서 결과가 달라지니 파일로 실행하는 편이 낫다.

첫 페이지에는 버튼과 횟수를 보여 줄 문단만 있다. JavaScript는 **DOM**을 통해 페이지의 요소를 찾고 바꾼다. `document.querySelector("#record")`가 `id="record"`인 요소를 찾아 주고, `textContent`로 그 안의 글자를 바꾼다.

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

맡기는 일은 `addEventListener`가 한다. 첫 번째 자리에 이벤트 종류, 두 번째 자리에 함수를 넣는다. 이벤트 이름에는 `on`이 붙지 않아서 `"onclick"`이라고 쓰면 버튼을 눌러도 조용하다([MDN addEventListener](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener)).

페이지를 열면 콘솔에 `Ready`만 찍히고 문단은 `Encounters: 0`이다. 등록만 했으니 `recordEncounter`는 아직 실행되지 않았다. 버튼을 누르면 그때부터 `1`, `2`로 올라간다.

지난주에 본 괄호 하나가 여기서도 문제를 만든다. `recordEncounter`는 함수 값이고, `recordEncounter()`는 지금 호출하라는 뜻이다. 등록하는 줄을 이렇게 바꿔 보자.

```js
button.addEventListener("click", recordEncounter());
```

누르지도 않았는데 횟수가 `1`이 되고, 바로 `TypeError`가 난다. 브라우저가 부른 게 아니라서 `event`에 아무것도 들어오지 않았고, `undefined`에서 `type`을 읽으려다 멈춘 것이다. 등록도 끝나지 않았고 `Ready`도 찍히지 않는다.

나도 처음에 이 괄호를 붙였다. 함수 이름 뒤에는 늘 괄호가 와야 하는 줄 알았다. 버튼 HTML만 한참 들여다봤는데, 문제는 등록하는 줄에 있었다.

`<script>`가 버튼보다 아래에 있는 데도 이유가 있다. 버튼이 만들어지기 전에 찾으면 `querySelector`가 `null`을 돌려주고, `null`에는 리스너를 붙일 수 없다. 선택자에 오타가 있을 때도 똑같은 오류를 만난다.

![이벤트 등록과 즉시 호출 비교 — recordEncounter는 함수 값을 전달하고 recordEncounter()는 지금 본문을 실행한다](./images/02-register-and-call.v2.png)

---

## 관찰 2 — 이벤트 객체는 일어난 일의 정보를 담는다

브라우저는 리스너를 부르면서 **이벤트 객체**를 하나 건네준다. 첫 예제의 `event`가 그것이다. 매개변수라서 이름은 마음대로 지어도 된다.

첫 예제를 다시 열고 버튼의 글자를 클릭하면 콘솔에 세 줄이 찍힌다.

- `event.type`은 `click`
- `event.target.tagName`은 `SPAN`
- `event.currentTarget.id`는 `record`

버튼을 눌렀는데 `target`이 `SPAN`이다. 글자가 버튼 안의 `<span>`에 들어 있으니 실제로 클릭된 요소는 `<span>`이고, 리스너가 붙은 요소는 버튼이다. **`target`은 클릭된 요소, `currentTarget`은 리스너가 붙은 요소다.** 글자를 피해 버튼 가장자리를 누르면 `target`도 `BUTTON`으로 바뀐다.

콘솔에 `event`를 통째로 찍을 때는 조심해야 한다. `currentTarget`은 리스너가 실행되는 동안에만 값이 있어서, 나중에 객체를 펼치면 `null`로 보일 수 있다. 예제에서 값을 하나씩 꺼내 찍은 이유다([MDN currentTarget](https://developer.mozilla.org/en-US/docs/Web/API/Event/currentTarget)).

---

## 관찰 3 — 같은 클릭이 부모의 리스너에도 도착한다

버튼을 감싼 `<section>`에도 같은 리스너를 붙이면 어떻게 될까? 파일을 아래 코드로 바꾸고 다시 버튼의 글자를 클릭한다.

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

한 번 클릭했는데 두 줄이 찍힌다.

```text
click SPAN record
click SPAN field
```

이런 로그를 처음 봤을 때는 마우스가 고장 나서 더블클릭된 줄 알고 몇 번을 다시 눌러 봤다. 그런데 클릭은 한 번이 맞았다. 같은 이벤트가 버튼에 들렀다가 바깥의 `<section>`까지 올라간 것이다. 이렇게 안쪽 요소에서 조상 쪽으로 퍼지는 것을 **버블링**(bubbling)이라고 한다. 두 줄 모두 `target`은 `SPAN`인데 `currentTarget`은 `record`에서 `field`로 바뀐다.

![클릭 이벤트의 버블링 — span에서 시작해 button과 section으로 전달되며 target은 SPAN, currentTarget은 record에서 field로 바뀐다](./images/03-event-bubbling.v2.png)

이번에는 버튼 말고 제목을 클릭해 보면 `click H1 field` 한 줄만 나온다. 제목에서 위로 올라가는 길에는 버튼이 없기 때문이다. 옆에 있다고 실행되지는 않고, 올라가는 길에 있는 리스너만 실행된다.

반대로 조상에서 안쪽으로 내려오는 **캡처링** 단계도 있지만, `addEventListener`를 기본값으로 쓰면 버블링 쪽에서 실행된다. 버블링하지 않는 이벤트도 있으니 `click`이 아닌 이벤트를 쓸 때는 문서를 한 번 보는 게 좋다([MDN 이벤트 버블링](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling)).

---

## 관찰 4 — 기본 동작 취소와 전파 중단은 다르다

링크를 누르면 페이지가 이동하고, 폼을 제출하면 데이터가 전송되면서 페이지가 새로 열린다. 브라우저가 원래 하는 일이라 리스너를 붙여도 그대로 일어난다. 폼으로 기록을 남기려는데 페이지가 새로 열리면 방금 적은 기록이 사라진다.

폼을 처음 만들었을 때 딱 이랬다. 콘솔에 로그가 번쩍하고 사라져서 코드가 실행되지 않은 줄 알았다. 실행은 됐고, 그다음에 페이지가 새로 열린 거였다.

아래 코드로 바꾸고, 입력창에 `Event Spark`를 적은 뒤 **Save note**를 누른다.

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

화면에 `Encounter: Event Spark`가 남고, 콘솔에는 `form true`와 `field true`가 찍힌다. `preventDefault()`가 폼 제출을 취소해서 페이지가 그대로 있는 것이다. `true`는 `defaultPrevented`의 값으로, 기본 동작이 취소됐다는 표시다. 그런데 바깥 `field`의 리스너도 실행됐다. 기본 동작을 취소해도 버블링은 계속된다.

버블링을 막는 메서드는 `stopPropagation()`이다. `preventDefault()` 다음 줄에 `event.stopPropagation()`을 넣으면 콘솔에 `form true`만 남는다.

두 메서드는 막는 대상이 다르다. `preventDefault()`를 지우고 `stopPropagation()`만 남기면 바깥 로그는 사라지지만 폼은 그대로 제출된다([MDN preventDefault](https://developer.mozilla.org/en-US/docs/Web/API/Event/preventDefault), [MDN stopPropagation](https://developer.mozilla.org/en-US/docs/Web/API/Event/stopPropagation)).

![기본 동작과 전파의 두 경로 — preventDefault는 폼 제출의 기본 동작을 취소하고 stopPropagation은 부모로 향하는 이벤트 전파를 막는다](./images/04-default-and-propagation.v3.png)

버튼의 `click` 대신 폼의 `submit`에 리스너를 붙인 덕분에, 입력창에서 Enter를 눌러도 똑같이 기록된다. 입력창을 비워 두면 `required` 검사에 먼저 걸려서 `submit` 이벤트가 아예 생기지 않는다.

---

## 관찰 5 — 해제하려면 등록한 그 함수가 필요하다

붙인 리스너는 `removeEventListener`로 뗀다. 이벤트 종류와 함께, 등록할 때 넘긴 바로 그 함수를 넘겨야 한다. 아래 버튼은 한 번 반응하고 나면 스스로 리스너를 뗀다.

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

두 번 눌러도 `Recorded`는 한 번만 찍힌다. 버튼은 여전히 눌리지만 부를 함수가 없다.

한 번만 실행할 거라면 등록할 때 세 번째 자리에 `{ once: true }`를 넣는 쪽이 더 짧다. 브라우저가 한 번 부른 뒤 알아서 떼어 준다([MDN 리스너 옵션](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener#once)).

화살표 함수를 그 자리에서 만들어 등록하면 떼기가 어려워진다. `() => console.log("Recorded")`를 두 번 쓰면 글자는 같아도 서로 다른 함수라서, 두 번째 것을 넘겨도 첫 번째 것은 떨어지지 않는다. 이걸 모르고 `removeEventListener`가 안 먹는다고 한참 투덜댄 적이 있다. 오류도 나지 않아서 더 헷갈렸다. 나중에 뗄 리스너라면 `recordEncounter`처럼 이름을 붙여 둔다.

---

## 정리

클릭이 이상하게 동작할 때 찾아볼 것들이다.

- 누르기 전에 실행된다: 등록할 때 함수 뒤에 `()`를 붙였다.
- 한 번 눌렀는데 여러 번 실행된다: 부모에도 리스너가 있거나, 새로 만든 함수를 여러 번 등록했다. 같은 함수는 다시 등록해도 하나로 남는다.
- 폼을 제출하면 페이지가 새로 열린다: `submit` 리스너에 `preventDefault()`가 없다.
- 리스너가 떨어지지 않는다: 등록한 함수와 다른 함수를 넘겼다.
- 엉뚱한 요소가 잡힌다: `target`과 `currentTarget`을 바꿔 썼다.

---

## 도감 기록

지난주 콜백에는 `formatter(name)`처럼 함수를 부르는 줄이 코드 안에 있었다. 이벤트에는 그 줄이 없다. 첫 예제에도 `recordEncounter`를 정의하는 줄과 등록하는 줄뿐이고, 부르는 일은 클릭이 생겼을 때 브라우저가 한다. 콜백을 건네받는 쪽이 브라우저로 바뀐 셈이다. 이걸 알고 나니 복사해서 쓰던 한 줄이 이제야 읽힌다.

캡처링은 아직 언제 써야 하는지 감이 안 온다. 지금까지는 기본값으로 충분했다.

다음에 만날 개체는 NO.019 프로미스 예언자다. 아직 끝나지 않은 작업의 성공과 실패를 Promise로 어떻게 다루는지 알아볼 예정이다.

세 번째 개체를 코딩 도감에 등록한다. **NO.018 이벤트 불꽃** — 클릭이나 입력처럼 발생한 동작을 코드에 알린다. JavaScript 챕터의 세 번째 칸을 채웠다.

![NO.018 이벤트 불꽃 등록 카드 — JavaScript 학습형, 클릭이나 입력처럼 발생한 동작을 코드에 알리는 특성, 진행도 3/5](./images/05-event-spark-registration.v2.png)
