---
title: "코딩 도감 #03 — 미디어 쿼리, 화면이 좁아지면"
description: "HTML/CSS 4주차. 뷰포트와 분기점을 살피고 브레이크포인트 기사를 관찰한다."
tags: [html, css, 코딩도감, 미디어쿼리, 반응형]
date: 2026-11-30
status: published
---

# 코딩 도감 #03 — 미디어 쿼리, 화면이 좁아지면

![HTML/CSS 네 번째 관찰 — 탐험가와 브레이크포인트 기사가 좁고 넓은 카드 배치를 살펴보는 표지](./images/thumbnail.png)

지난 관찰에서는 캐스케이드 위버와 함께 어떤 CSS 선언이 남는지 따라갔다. 이제 도감 카드 세 장을 나란히 놓아 보려 한다. 넓은 창에서는 여유가 있지만 창을 좁히면 글을 읽을 자리가 부족해진다. 같은 HTML을 두고도 배치를 달리할 수 있을까?

네 번째 길목에는 **브레이크포인트 기사**가 기다린다. 이번에는 화면의 조건을 읽고, 그 조건에 맞는 CSS를 후보로 들이는 방법을 노트에 적는다.

![브레이크포인트 기사 Lv.4와 조우 — 빈 페이지의 도감을 든 탐험가와 화면 조건을 지키는 기사](./images/01-breakpoint-knight-encounter.v2.png)

---

## 개체 정보

- 도감 번호: NO.014
- 이름: 브레이크포인트 기사
- 분류: HTML/CSS 학습형
- 특성: 화면 조건에 따라 다른 CSS를 적용한다
- 출현 빈도: 매우 높음 (같은 내용을 여러 화면 크기에서 보여줄 때 만남)
- 위험도: ⚠️⚠️ (조건이 맞는 것과 선언이 최종 선택되는 것을 혼동하기 쉽다)

---

## 처음 만났을 때의 인상

기사 앞에서 질문 세 개를 펼친다.

- ‘화면 너비’는 모니터 전체일까, 웹페이지를 배치하는 영역일까?
- 조건 안에 넣은 CSS는 바깥의 CSS를 통째로 교체할까?
- 분기점은 기기 이름을 보고 정할까, 내용이 불편해지는 지점에서 정할까?

오늘은 너비 조건 하나로 시작한다. 브라우저 창의 크기를 바꾸며 카드가 한 열에서 두 열로 바뀌는 작은 실험이다. 미디어 쿼리는 출력 매체와 환경의 특징을 검사하는 조건식이며, 너비 외에도 여러 특징을 다룬다. 문법의 범위는 [Media Queries 명세](https://www.w3.org/TR/mediaqueries-5/)에서 확인할 수 있다.

---

## 관찰 1 — 뷰포트는 내용을 배치하는 창이다

웹페이지의 배치를 계산하는 기준 영역을 **뷰포트(viewport)**라고 부른다. 이번 `width` 미디어 쿼리가 보는 것은 그 뷰포트의 너비다. 모니터 해상도나 카드 요소 하나의 너비를 직접 묻는 조건은 아니다. 데스크톱에서 브라우저 창을 줄이면 이 기준도 달라진다([Media Queries의 width 정의](https://www.w3.org/TR/mediaqueries-5/#width)).

여기서 `px`는 CSS 픽셀이다. 고밀도 화면의 물리 픽셀 한 점과 항상 일대일로 대응하지 않는다. 그래서 기기 사양의 해상도를 그대로 미디어 쿼리에 옮겨 적지는 않는다.

휴대전화에서는 HTML의 `<head>`에 다음 설정도 둔다.

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

모바일 브라우저는 이 설정이 없으면 페이지를 넓은 가상 뷰포트에 배치한 뒤 축소해서 보여줄 수 있다. `width=device-width`는 기기 너비에 맞는 CSS 픽셀 기준을 사용하도록 하고, `initial-scale=1`은 초기 확대 비율을 정한다. 이 태그가 레이아웃 자체를 반응형으로 만들어 주지는 않는다. 실제 배치는 CSS에서 정한다([MDN viewport 안내](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport)).

---

## 관찰 2 — 조건이 맞으면 선언이 후보에 들어온다

기본 배치는 한 열로 두고, 공간이 충분해지면 두 열을 허용해 본다.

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

`@media` 뒤의 괄호가 조건이고, 그 안에는 평소처럼 선택자와 선언을 쓴다. `min-width: 640px`는 **뷰포트 너비가 640 CSS 픽셀 이상**일 때 참이다. 정확히 640px도 포함한다. 창을 다시 줄이면 조건이 거짓이 되어 안쪽 선언이 적용 후보에서 빠진다([MDN 미디어 쿼리 안내](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using)).

![639px에서는 기본 한 열, 640px에서는 미디어 쿼리 조건이 참이 되어 두 열이 되는 비교](./images/02-viewport-condition.png)

Grid는 자식 요소를 행과 열에 배치하는 CSS 레이아웃이다. 여기서 `1fr`은 남은 공간의 한 몫, `repeat(2, ...)`는 같은 열 두 개를 뜻한다. `minmax(0, 1fr)`은 열의 최소 크기를 0으로 두고 여유 공간을 나눠 갖게 한다. 긴 내용의 줄바꿈은 별도로 챙긴다([MDN grid-template-columns](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/grid-template-columns)). 오늘은 Grid 전체보다 **어느 조건에서 열 정의가 바뀌는지**에 집중한다.

미디어 쿼리는 명시도를 높이지 않는다. 위 예제의 `.specimens`는 안팎 모두 같은 명시도다. 같은 작성자의 일반 선언이고 다른 우선 조건도 같으므로, 조건이 참일 때 뒤에 있는 두 열 선언이 남는다. `display: grid`는 바깥에서 계속 적용된다. 지난주처럼 속성별로 읽는다.

---

## 관찰 3 — 한 열에서 시작해 필요한 만큼 넓힌다

작은 화면에서도 읽을 수 있는 기본 배치를 먼저 만들고, 넓은 조건에서 필요한 선언을 더하는 방식을 흔히 **모바일 우선(mobile first)**이라고 부른다. 휴대전화를 식별하는 코드가 아니라 CSS를 쌓는 출발점이다.

다음을 UTF-8 파일 `media-query.html`에 저장하고 브라우저에서 연다. 한·영 노트를 같은 코드로 비교할 수 있도록 예제 내용은 영어로 통일한다.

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

`gap`은 카드 사이의 간격이다. `max-width`는 내용 영역이 계속 넓어지지 않도록 상한을 둔다. 맨 위의 `box-sizing: border-box`는 지난 스타일 셸에서 쓴 설정을 그대로 가져왔다. 카드의 `min-width: 0`은 미디어 조건이 아니라 CSS 속성이다. 이름은 같지만 `@media`의 괄호 안에서는 뷰포트 너비를 묻고, 선언으로 쓰면 그 요소의 최소 너비를 정한다. 여기서는 내용이 길어도 카드가 열 너비에 맞춰 줄어들 수 있게 한다. `overflow-wrap: anywhere`는 끊기지 않는 긴 문자열도 필요할 때 줄바꿈하게 한다.

예상 배치는 다음과 같다. 숫자는 모두 **뷰포트 너비**다.

| 너비 | 참인 너비 조건 | 최종 열 수 |
| --- | --- | --- |
| 639px | 없음 | 1열 |
| 640px | `min-width: 640px` | 2열 |
| 959px | `min-width: 640px` | 2열 |
| 960px | `min-width: 640px`, `min-width: 960px` | 3열 |

![한 열 기본 배치에서 640px 두 열, 960px 세 열로 확장되는 흐름](./images/03-mobile-first-flow.v2.png)

960px에서는 두 조건이 **동시에 참**이다. 브라우저가 960px 블록 하나만 고르는 `if / else`가 아니다. 같은 명시도와 우선 조건에서 더 뒤의 세 열 선언이 남는다. 바깥 선언과 640px 안의 선언 중 다른 속성이 있다면 그것도 함께 적용될 수 있다.

---

## 관찰 4 — 분기점에서도 캐스케이드는 계속된다

**분기점(breakpoint)**은 조건을 기준으로 배치가 달라지는 경계다. 여기서는 640px와 960px이다. 조건의 숫자가 크다고 선언의 힘이 더 세지는 것은 아니다.

원래 파일을 복사한 뒤 실험한다.

1. 두 `@media` 블록의 순서만 뒤집는다. 960px 이상에서는 둘 다 참이고, 이제 뒤에 있는 640px 블록의 두 열 선언이 남는다.
2. 원래 순서로 돌린다. 640px 블록의 선택자만 `main .specimens`로 바꾼다. 960px 이상에서도 이 선택자가 더 구체적이므로 두 열이 남는다.
3. 원래 선택자로 되돌리고 다음 관찰로 넘어간다.

![960px에서 두 조건이 모두 참이며 같은 명시도에서는 뒤의 선언이 선택되는 비교](./images/05-query-cascade.png)

첫 실험은 선언 순서, 둘째는 명시도에 관한 것이다. 조건을 만족했는지 먼저 확인하고, 적용 가능한 선언 사이에서 캐스케이드를 따라간다. `!important`, 레이어 같은 다른 조건이 없는 오늘의 예제에서는 지난주에 읽은 비교가 그대로 이어진다.

---

## 관찰 5 — 기기 목록보다 내용의 불편을 관찰한다

640px와 960px는 이 예제를 위한 출발점이다. 모든 휴대전화·태블릿·데스크톱을 나누는 표준 경계가 아니다. 실제 글자 길이와 카드 수를 넣고 좁은 곳부터 넓혀 보며, 두 열이나 세 열로 놓아도 읽을 공간이 충분한지 확인한다. 분기점을 내용에 맞춰 정하는 과정은 [web.dev의 반응형 디자인 안내](https://web.dev/articles/responsive-web-design-basics#breakpoints)에서도 권한다.

브라우저 개발자 도구의 반응형 화면에서 다음 순서로 확인한다.

1. 원래 예제로 돌아와 너비를 639 / 640 / 959 / 960px로 바꾸고 경계 양쪽을 비교한다.
2. `.specimens`를 선택해 조건이 활성화됐는지, 어떤 `grid-template-columns`가 남았는지 확인한다. 계산된 값은 `repeat(...)` 대신 실제 열 너비들로 표시될 수 있다.
3. 320px처럼 좁은 너비와 경계 사이의 임의 너비에서도 가로 스크롤과 글자 잘림을 확인한다.
4. 카드 문장을 더 길게 바꾸고 확대해 읽는다. 특정 너비의 짧은 예제만 통과했는지 살핀다.

작은 화면에서 열 수가 그대로라면 뷰포트 설정과 미디어 조건부터 읽는다. 조건이 활성화됐는데 배치가 다르다면 선택자와 선언 순서를 본다. 글이 넘친다면 고정 너비나 긴 문자열처럼 내용의 최소 크기를 붙잡는 요인도 살핀다.

너비만이 미디어 쿼리의 조건은 아니다. `prefers-reduced-motion`은 사용자의 움직임 감소 선호를 확인하는 예다. 배치의 반응형 처리와 사용자의 이용 조건을 함께 보는 일은 접근성을 살필 때도 중요하다([MDN prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion)).

---

## 정리

- `width` 미디어 쿼리는 뷰포트의 CSS 픽셀 너비를 본다.
- 뷰포트 메타 태그를 두고, 실제 배치는 유연한 CSS로 정한다.
- 기본 배치를 먼저 만들고 `min-width` 조건으로 필요한 선언을 더할 수 있다.
- 조건이 참이면 선언이 후보가 된다. 미디어 쿼리가 명시도를 높이지는 않는다.
- 여러 조건이 동시에 참일 수 있다. 최종 값은 여전히 캐스케이드로 정한다.
- 분기점은 내용에 맞춰 정하고 경계의 양쪽과 중간 너비도 확인한다.

---

## 도감 기록

구조 새싹에게서 내용의 역할을, 스타일 셸에게서 상자의 경계를, 캐스케이드 위버에게서 값이 남는 이유를 읽었다. 브레이크포인트 기사 옆에서는 **그 값을 적용할 환경의 조건**을 노트에 더한다.

창을 줄이는 일은 도감을 작게 복사하는 일만은 아니다. 같은 내용을 계속 읽을 수 있게, 공간이 달라질 때 배치를 다시 고르는 일이다.

네 번째 개체를 코딩 도감에 등록한다. **NO.014 브레이크포인트 기사** — 화면 조건에 따라 다른 CSS를 적용한다. HTML/CSS 챕터 다섯 칸 중 네 칸이 채워졌다.

![NO.014 브레이크포인트 기사 등록 카드 — HTML/CSS 학습형, 화면 조건에 따라 다른 CSS 적용, 진행도 4/5](./images/04-breakpoint-knight-registration.png)
