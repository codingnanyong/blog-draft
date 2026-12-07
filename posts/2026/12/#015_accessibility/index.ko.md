---
title: "코딩 도감 #03 — 접근성, 같은 페이지에 닿는 여러 길"
description: "HTML/CSS 5주차. 키보드·이름·대비를 살피며 접근성으로 챕터를 마무리한다."
tags: [html, css, 코딩도감, 접근성, 웹접근성]
date: 2026-12-07
status: published
---

# 코딩 도감 #03 — 접근성, 같은 페이지에 닿는 여러 길

![HTML/CSS 마지막 관찰 — 탐험가와 반응형 레이아웃 성기사가 키보드로 이어진 페이지의 길을 살펴보는 표지](./images/thumbnail.png)

지난 관찰에서는 창의 너비에 따라 도감 카드의 열 수를 바꿨다. 좁은 화면에서도 글이 잘리지 않도록 배치를 고른 셈이다. 그런데 화면에 카드가 잘 들어온다는 것만으로 관찰을 끝내도 될까? 마우스를 내려놓았을 때도 같은 내용에 닿을 수 있는지 궁금해진다.

HTML/CSS 챕터의 마지막 길목에는 **반응형 레이아웃 성기사**가 기다린다. 이름은 배치를 떠올리게 하지만, 이번 개체가 지키는 개념은 **접근성**(accessibility)이다. 키보드와 보조 기술을 포함한 다양한 사용자가 페이지를 이용할 수 있게 하는 일을 관찰한다.

![반응형 레이아웃 성기사 Lv.5와 조우 — 빈 도감을 든 탐험가 앞에 지팡이와 층진 갑옷을 갖춘 성기사가 서 있다](./images/01-paladin-encounter.png)

---

## 개체 정보

- 도감 번호: NO.015
- 이름: 반응형 레이아웃 성기사
- 분류: HTML/CSS 학습형
- 특성: 키보드와 보조 기술을 포함한 다양한 사용자가 이용할 수 있게 한다
- 출현 빈도: 매우 높음 (내용을 읽거나 링크와 입력 요소를 이용할 때 만남)
- 위험도: ⚠️⚠️⚠️ (눈으로 확인한 모양만으로 이용 가능 여부를 판단하기 쉽다)

---

## 처음 만났을 때의 인상

성기사 앞에서는 질문의 방향이 달라진다.

- 제목처럼 보이는 글자가 보조 기술에도 제목으로 전달될까?
- 키보드로 이동할 때 지금 위치를 알 수 있을까?
- 이미지와 입력 요소의 뜻을 화면 밖에서도 알 수 있을까?
- 글자를 확대해도 내용과 조작할 자리가 남아 있을까?

오늘은 작은 도감 페이지를 대상으로 구조, 키보드, 이름, 읽기 조건을 차례로 살핀다. 접근성을 특정 속성 하나로 해결하는 일로 생각하기보다, 같은 내용에 닿는 여러 경로를 확인하는 관찰이다. 아래 실험은 출발점이며 WCAG 전체 충족을 판정하는 검사는 아니다.

---

## 관찰 1 — 모양에 역할과 이름을 더한다

첫 주에 만난 시맨틱 HTML이 다시 등장한다. `<h1>`은 글자를 크게 만드는 장식만이 아니라 제목이라는 의미를 전달한다. `<main>`은 주요 내용을 나타낸다. 이런 구조는 스크린 리더 사용자가 영역과 제목을 따라 탐색할 때도 쓰인다([WAI 페이지 구조 안내](https://www.w3.org/WAI/tutorials/page-structure/)).

링크와 버튼도 역할부터 고른다. 다른 위치로 이동하면 `href`가 있는 `<a>`, 어떤 동작을 실행하면 `<button>`을 출발점으로 삼는다.

```html
<a href="#checks">Read the checklist</a>
<button type="button">Save observation</button>
```

링크는 아래 예제의 `id="checks"` 위치로 이동한다. 버튼은 이름과 기본 키보드 조작을 갖추지만, 위 코드만으로 저장 기능이 생기지는 않는다. 실제 저장 동작은 별도로 구현해야 한다. 버튼 패턴의 기본 활성화 키는 `Enter`와 `Space`다([WAI 버튼 패턴](https://www.w3.org/WAI/ARIA/apg/patterns/button/)).

`<div role="button">`이라고 쓰면 역할은 전달할 수 있지만, 초점 이동과 키보드 동작까지 자동으로 생기지는 않는다. ARIA는 보조 기술에 의미를 전달하는 수단이다. 이미 맞는 HTML 요소가 있다면 그 기본 동작을 먼저 쓴다([WAI의 ARIA 사용 원칙](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/)).

여기서 **역할**(role)은 어떤 종류의 요소인지, **접근 가능한 이름**(accessible name)은 어느 요소인지 구별하는 이름이다. 버튼의 `Save observation`, 뒤에서 볼 체크박스의 연결된 레이블이 그 예다.

![구조와 이름 — h1은 제목, href가 있는 a는 링크, label과 연결된 input은 이름 있는 체크박스로 전달된다](./images/02-role-and-name.png)

---

## 관찰 2 — 키보드가 지나는 자리를 따라간다

키보드로 페이지를 읽는다고 모든 문장에 `Tab`을 눌러 가는 것은 아니다. `Tab`은 보통 링크나 입력 요소처럼 초점을 받을 수 있는 요소 사이를 이동한다. 스크린 리더는 별도의 읽기·제목 탐색 명령도 제공한다. 읽기 순서와 `Tab` 순서는 구별해서 본다.

오늘의 예제에서는 다음 키를 관찰한다.

| 키 | 관찰할 동작 |
| --- | --- |
| `Tab` | 다음 초점 가능한 요소로 이동 |
| `Shift + Tab` | 이전 초점 가능한 요소로 이동 |
| `Enter` | 초점이 있는 링크를 따라 이동 |
| `Space` | 초점이 있는 체크박스를 선택하거나 해제 |

**초점**(focus)은 지금 키보드 입력을 받을 위치다. `:focus-visible`은 브라우저가 초점 표시가 필요하다고 판단한 경우를 선택한다. 키보드 이동은 대표적인 경우다. 초점 테두리를 없애는 대신, 현재 위치를 읽을 수 있게 둔다([WCAG 초점 표시 설명](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html)).

```css
:focus-visible {
  outline: 3px solid #245a81;
  outline-offset: 4px;
}
```

기본 `Tab` 순서는 문서 구조의 영향을 받는다. CSS로 보이는 위치만 바꾸면 화면 순서와 키보드 순서가 어긋날 수 있다. 양수 `tabindex`로 순서를 다시 짜기 전에 HTML의 내용 순서부터 살핀다([WAI 초점 순서 설명](https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html)).

---

## 관찰 3 — 작은 도감 페이지를 키보드로 연다

다음을 UTF-8 파일 `accessibility.html`로 저장하고 브라우저에서 연다. 한·영 원고의 실험을 맞추기 위해 예제 내용은 영어로 통일한다. 체크박스와 접고 펼치기는 HTML의 기본 동작을 사용한다.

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

`lang="en"`은 예제의 주된 언어를 나타낸다. 한국어 내용으로 바꾼다면 `ko`로 맞춘다. `nav`의 `aria-label`은 탐색 영역에 이름을 붙인다. 체크박스는 `label`의 `for`와 `input`의 `id`를 같은 값으로 연결했다. 눈에 보이는 `Observation complete`가 체크박스의 이름이 된다([WAI 입력 요소의 레이블](https://www.w3.org/WAI/tutorials/forms/labels/)).

맨 앞의 건너뛰기 링크는 반복 탐색을 지나 주요 내용으로 이동하는 길이다. 대상인 `main`의 `tabindex="-1"`은 그 요소가 초점을 받을 수 있게 하면서 일반 `Tab` 이동에는 끼어들지 않게 한다. 제목이나 문단 전부에 `tabindex="0"`을 붙일 필요는 없다([WAI 건너뛰기 링크 기법](https://www.w3.org/WAI/WCAG22/Techniques/general/G1)).

마우스를 내려놓고 다음 순서로 확인한다. 브라우저 UI에 초점이 있다면 먼저 페이지 안으로 이동한다.

1. `Tab`으로 `Skip to field notes`에 도달한다. 테두리가 보이는지 확인한다.
2. `Enter`로 주요 내용에 이동한 뒤 `Tab`을 누른다. 체크박스가 다음 조작 대상이다.
3. `Space`로 체크박스를 선택하고, 다시 눌러 해제한다. 레이블을 클릭해도 같은 체크박스가 바뀌는지 비교한다.
4. `Tab`으로 `Keyboard checks`에 이동한다. `Enter`로 펼쳐 확인하고 다시 접는다.
5. `Shift + Tab`으로 체크박스로 돌아간다. 반대 방향으로도 길이 이어지는지 본다.

![주요 내용으로 건너뛴 뒤 Tab으로 체크박스에 도달하고 Space로 전환한 다음 Tab으로 요약에 이동하는 키보드 흐름](./images/03-keyboard-path.png)

체크박스의 선택과 상세 내용의 펼침은 브라우저가 처리한다. 파일에 관찰 결과를 영구 저장하는 기능은 없다. 스크린 리더를 사용할 수 있다면 체크박스의 이름·역할·선택 상태와 요약의 펼침 상태도 확인한다. 구체적인 읽기 문구는 브라우저와 보조 기술 조합에 따라 달라질 수 있다.

---

## 관찰 4 — 이미지와 입력에도 뜻을 연결한다

이미지를 추가할 때는 파일 이름보다 **그 자리에서 전달하는 정보**부터 적는다. 성기사의 생김새가 관찰 대상이라면 다음처럼 쓸 수 있다. `paladin.png`는 실제 이미지 파일의 경로로 바꾼다.

```html
<img src="paladin.png" alt="An orange paladin holding a staff beside layered armor.">
```

같은 그림이 옆 문장을 꾸미기만 하고 정보를 더하지 않는다면 빈 대체 텍스트를 쓴다.

```html
<img src="paladin.png" alt="">
```

`alt=""`와 `alt` 생략은 다르다. 장식 이미지에는 빈 값을 명시한다. 링크나 버튼 안에서 이미지가 유일한 내용이라면, 모양보다 그 링크의 목적이나 버튼의 동작을 이름으로 전달해야 한다. 복잡한 설명 그림의 핵심 정보는 본문에도 풀어 둔다. 같은 이미지도 쓰임새에 따라 설명이 달라진다([WAI 대체 텍스트 결정 트리](https://www.w3.org/WAI/tutorials/images/decision-tree/)).

![이미지의 쓰임새 비교 — 정보를 전하면 내용을 설명하고, 장식이면 alt 빈 값, 링크 안의 유일한 내용이면 목적을 설명한다](./images/05-image-purpose.png)

입력 요소의 이름도 눈에 보이는 설명과 연결한다. 텍스트 입력에서 `placeholder`는 입력 예시를 보여주는 힌트로 쓰고, 지속적으로 보이는 레이블을 대신하게 하지 않는다. 예제의 체크박스처럼 `label`을 연결하면 화면에서 읽는 이름과 조작 대상이 이어진다.

---

## 관찰 5 — 색과 크기가 바뀌어도 읽을 수 있는지 본다

본문과 배경은 눈대중만으로 비교하지 않는다. WCAG 2.2의 텍스트 최소 대비(Level AA)는 일반 텍스트 **4.5:1 이상**, 큰 텍스트 **3:1 이상**이다. 큰 텍스트의 기준은 대략 24 CSS px 이상, 또는 굵은 글씨 약 18.7 CSS px 이상이다. 비활성 요소나 로고 같은 예외도 있으므로 숫자를 모든 픽셀에 똑같이 대입하지는 않는다([WCAG 최소 대비 설명](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)).

예제는 본문 `#333333`, 링크 `#9b3e16`, 배경 `#fff8ee`를 쓴다. 대비 검사 도구에서 실제 전경색과 배경색의 조합을 확인한다. 링크에는 밑줄을 남겨 색만으로 구별하지 않게 했다. 체크 여부 역시 색만 바꾸는 대신 브라우저의 체크 표시로 전달한다.

지난주의 반응형 배치는 **확대해서 읽는 상황**으로도 이어진다. 다음을 각각 확인한다.

1. 브라우저를 200%로 확대하고 글과 조작 요소가 잘리거나 겹치지 않는지 본다.
2. 이 예제를 320 CSS px 너비에서 확인한다. 문장이 줄바꿈되고 두 카드가 한 열에 놓이는지 본다.
3. 넓은 창을 400%로 확대해서도 살핀다. 예를 들어 1280 CSS px 너비에서 시작해 400%로 확대하면 대략 320 CSS px 너비에 해당한다.
4. 체크박스 옆 문장을 길게 바꾸고 같은 과정을 반복한다. `overflow: hidden`으로 잘라서 가로 넘침을 숨기지는 않는다.

200%의 텍스트 확대와 320 CSS px에서의 재배치는 서로 다른 기준이다. 재배치는 정보를 잃지 않으면서 보통 두 방향으로 스크롤하지 않아도 되게 하는 데 초점이 있다. 지도나 데이터 표처럼 의미상 2차원 배치가 필요한 부분에는 예외가 있다([WCAG 텍스트 확대 설명](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), [WCAG 재배치 설명](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)).

자동 검사 도구는 빠진 레이블이나 일부 대비 문제를 찾는 데 도움이 된다. 다만 이름이 실제 목적을 설명하는지, 키보드 이동이 자연스러운지까지 자동 점수만으로 결론 내리지는 않는다. 직접 읽고 조작하는 확인을 함께 둔다([WAI 평가 도구 안내](https://www.w3.org/WAI/test-evaluate/tools/)).

---

## 정리

- 의미에 맞는 HTML 요소로 역할과 기본 동작을 먼저 확보한다.
- `Tab` 이동과 문서 읽기를 구별하고, 현재 초점이 보이게 둔다.
- 입력 요소에는 연결된 레이블을, 이미지에는 쓰임새에 맞는 대체 텍스트를 둔다.
- 텍스트 대비를 확인하고, 색 외에도 밑줄·문자·표시로 뜻을 전한다.
- 확대와 좁은 너비를 각각 확인하고, 내용이나 조작 요소가 사라지지 않게 한다.
- 자동 검사 결과에 직접 하는 키보드·보조 기술 확인을 더한다.

---

## 도감 기록

구조 새싹에게서는 내용의 의미를, 스타일 셸에게서는 상자의 경계를 읽었다. 캐스케이드 위버와 값이 남는 순서를 따라가고, 브레이크포인트 기사와 환경의 조건을 살폈다. 마지막 성기사 앞에서는 그 구조와 배치에 **여러 방식으로 읽고 조작하는 길이 이어져 있는지**를 묻는다.

HTML과 CSS로 모양을 만드는 동안에도, 제목을 찾고 링크를 따라가고 입력을 바꾸는 사람의 경로가 함께 만들어진다. 도감의 마지막 칸에는 그 경로를 확인하는 질문을 남긴다.

다음 챕터는 JavaScript다. NO.016 스크립트 불꽃과 함께 값을 이름에 연결하는 변수부터 관찰할 예정이다.

다섯 번째 개체를 코딩 도감에 등록한다. **NO.015 반응형 레이아웃 성기사** — 키보드와 보조 기술을 포함한 다양한 사용자가 이용할 수 있게 한다. HTML/CSS 챕터 다섯 칸을 모두 채웠다.

![NO.015 반응형 레이아웃 성기사 등록 카드 — HTML/CSS 학습형, 키보드와 보조 기술을 포함한 다양한 사용자가 이용할 수 있게 한다, 진행도 5/5 및 HTML/CSS 챕터 완료](./images/04-paladin-registration.png)
