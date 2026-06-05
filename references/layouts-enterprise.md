# Enterprise Layouts

These are the default base layouts for the enterprise PPT skill. They are intentionally few and structural; the router adapts content into them rather than inventing new page types.

All slides must use:

```html
<section class="slide [optional: dark|grey|accent]"
  data-layout="ENT-..."
  data-slide-type="..."
  data-text-density="low|medium|high"
  data-title="Short title"
  data-route="slide_type=content;item_count=4;text_density=medium;priority=structure">
```

`data-route` is required. It must reflect the planning table and include at least `slide_type`, `item_count`, `text_density`, and `priority`.

## Capacity Table

| Layout | Use | Capacity |
|---|---|---|
| `ENT-COVER` | opening | short title, subtitle, metadata |
| `ENT-TOC-COMPACT` | 3-4 sections | 4 section cards |
| `ENT-TOC-EXTENDED` | 5-9 sections | grouped list |
| `ENT-CHAPTER` | chapter divider | title, goal, mini agenda |
| `ENT-SECTION` | soft section break | title, transition note |
| `ENT-CONTENT-1` | one conclusion | one claim plus proof |
| `ENT-CONTENT-3` | three peer ideas | 3 cards |
| `ENT-CONTENT-4` | four peer ideas | 2x2 grid |
| `ENT-CONTENT-5` | five uneven ideas | 1 main + 4 secondary |
| `ENT-CONTENT-6` | six compact items | 2x3 matrix |
| `ENT-PROCESS` | ordered steps | 3-7 steps |
| `ENT-COMPARE` | before/after | two sides |
| `ENT-DATA` | KPI/report page | 1 hero KPI + 3 supporting KPIs |
| `ENT-IMAGE-TEXT` | screenshot/photo + explanation | one image + 3 notes |
| `ENT-IMAGE-ANNOTATION` | image with callouts | one image + 2-4 callouts |
| `ENT-CASE` | case narrative | background/problem/action/result |
| `ENT-PRACTICE` | training exercise | task + workspace |
| `ENT-SUMMARY` | recap | 3 takeaways + next action |
| `ENT-CLOSING` | final close | statement + actions |

## Shared Shell

Every slide should keep a stable chrome and footer:

```html
<section class="slide" data-layout="ENT-CONTENT-4" data-slide-type="content" data-text-density="medium" data-title="四块内容" data-route="slide_type=content;item_count=4;text_density=medium;priority=structure">
  <div class="e-canvas">
    <header class="e-chrome">
      <div class="left"><span>INTERNAL TRAINING</span><span class="e-tag">CONTENT</span></div>
      <div class="right">MODULE 01 / 04</div>
    </header>
    <div class="e-frame">
      <!-- layout body -->
    </div>
    <footer class="e-foot"><span>ENTERPRISE PPT SKILL</span><strong>04</strong></footer>
  </div>
</section>
```

## ENT-COVER

```html
<section class="slide accent" data-layout="ENT-COVER" data-slide-type="cover" data-text-density="low" data-title="课程封面" data-route="slide_type=cover;item_count=1;text_density=low;priority=structure">
  <div class="e-canvas">
    <header class="e-chrome"><div class="left"><span>ENTERPRISE DECK</span></div><div class="right">CONFIDENTIAL</div></header>
    <div class="e-grid-12">
      <div class="span-8 e-stack" style="align-self:center">
        <div class="e-kicker" data-anim>COURSE / 2026</div>
        <h1 class="e-hero" data-anim style="--i:1">企业内部培训课件标题</h1>
        <p class="e-lead" data-anim style="--i:2">一句话说明课程目标、适用对象或汇报价值。</p>
      </div>
      <div class="span-4 e-ink-panel" data-anim style="--i:3;align-self:end">
        <div class="e-meta">FORMAT</div>
        <h2 class="e-title-md">Training / Report / Product</h2>
      </div>
    </div>
    <footer class="e-foot"><span>INTERNAL USE</span><strong>01</strong></footer>
  </div>
</section>
```

## ENT-TOC-COMPACT

Use for 3-4 sections.

```html
<div class="e-frame">
  <div class="e-row"><h2 class="e-title-xl">目录</h2><span class="e-tag line">COURSE MAP</span></div>
  <div class="e-three">
    <article class="e-toc-card active" data-fit="item"><div class="num">01</div><h3>基础概念</h3><p class="e-body-sm">建立统一语言和课程边界。</p></article>
    <article class="e-toc-card" data-fit="item"><div class="num">02</div><h3>核心流程</h3><p class="e-body-sm">拆解标准动作。</p></article>
    <article class="e-toc-card" data-fit="item"><div class="num">03</div><h3>案例练习</h3><p class="e-body-sm">完成一次输出。</p></article>
  </div>
</div>
```

## ENT-TOC-EXTENDED

Use for 5-9 sections. More than 9 sections should split.

```html
<div class="e-split">
  <div class="e-ink-panel"><h2 class="e-title-lg">EXTENDED MAP</h2><p class="e-body">超过 4 个小节时，目录改为分组列表。</p></div>
  <div class="e-toc-list">
    <div><div class="e-kicker">A / 基础</div><div class="e-toc-row"><span class="num">01</span><span>课程导入</span></div><div class="e-toc-row"><span class="num">02</span><span>概念框架</span></div></div>
    <div><div class="e-kicker">B / 实操</div><div class="e-toc-row"><span class="num">03</span><span>流程拆解</span></div><div class="e-toc-row"><span class="num">04</span><span>案例演示</span></div></div>
    <div><div class="e-kicker">C / 迁移</div><div class="e-toc-row"><span class="num">05</span><span>复盘清单</span></div><div class="e-toc-row"><span class="num">06</span><span>课后任务</span></div></div>
  </div>
</div>
```

## ENT-CHAPTER

```html
<section class="slide dark" data-layout="ENT-CHAPTER" data-slide-type="chapter" data-text-density="low" data-title="章节页" data-route="slide_type=chapter;item_count=1;text_density=low;priority=structure">
  <div class="e-canvas">
    <header class="e-chrome"><div class="left"><span>MODULE DIVIDER</span></div><div class="right">02 / 06</div></header>
    <div class="e-grid-12">
      <div class="span-4"><div class="e-kpi" data-anim>02</div></div>
      <div class="span-7 e-stack" style="align-self:center">
        <div class="e-kicker" data-anim style="--i:1">NEXT MODULE</div>
        <h2 class="e-title-xl" data-anim style="--i:2">核心流程：从演示到复现</h2>
        <p class="e-lead" data-anim style="--i:3">本章目标：让学员能把复杂能力拆成可讲、可练、可反馈的步骤。</p>
      </div>
    </div>
    <footer class="e-foot"><span>CHAPTER</span><strong>02</strong></footer>
  </div>
</section>
```

## ENT-SECTION

Use when a full dark chapter divider would interrupt the rhythm too much.

```html
<section class="slide grey" data-layout="ENT-SECTION" data-slide-type="chapter" data-text-density="low" data-title="小节转场" data-route="slide_type=chapter;item_count=1;text_density=low;priority=structure">
  <div class="e-canvas">
    <header class="e-chrome"><div class="left"><span>SECTION BREAK</span><span class="e-tag">MODULE</span></div><div class="right">03 / 06</div></header>
    <div class="e-split">
      <div><div class="e-kpi">03</div></div>
      <div class="e-stack" style="align-self:center">
        <div class="e-kicker">NEXT SECTION</div>
        <h2 class="e-title-xl">小节标题</h2>
        <p class="e-lead">用一句话说明接下来要解决的问题。</p>
      </div>
    </div>
    <footer class="e-foot"><span>SECTION</span><strong>03</strong></footer>
  </div>
</section>
```

## Content Blocks

`ENT-CONTENT-3`, `ENT-CONTENT-4`, `ENT-CONTENT-5`, and `ENT-CONTENT-6` use the same block component. Pick structure by `item_count`.

```html
<div class="e-frame">
  <div class="e-stack">
    <div class="e-kicker">ITEMS = 4</div>
    <h2 class="e-title-lg">四块内容标题</h2>
    <p class="e-body">一行说明这四块内容之间的关系。</p>
  </div>
  <div class="e-four">
    <article class="e-block" data-fit="item"><div class="num">01</div><h3>背景</h3><p>为什么需要关注这个问题。</p></article>
    <article class="e-block ink" data-fit="item"><div class="num">02</div><h3>问题</h3><p>当前做法卡在哪里。</p></article>
    <article class="e-block" data-fit="item"><div class="num">03</div><h3>方法</h3><p>标准动作如何展开。</p></article>
    <article class="e-block" data-fit="item"><div class="num">04</div><h3>输出</h3><p>学完之后交付什么。</p></article>
  </div>
</div>
```

For 5 items, use one left `e-ink-panel` plus a 2x2 secondary grid. For 6 items, use `e-six`.

## ENT-PROCESS

```html
<div class="e-split">
  <div class="e-stack"><div class="e-kicker">PROCESS</div><h2 class="e-title-lg">四步教学流程</h2><p class="e-body">适合讲师带练：每一步只有一个动作。</p></div>
  <div class="e-process">
    <article class="e-step"><div class="num">01</div><div><h3>Define</h3><p class="e-body-sm">定义这节课唯一要解决的问题。</p></div></article>
    <article class="e-step active"><div class="num">02</div><div><h3>Demo</h3><p class="e-body-sm">用完整案例展示标准动作。</p></div></article>
    <article class="e-step"><div class="num">03</div><div><h3>Practice</h3><p class="e-body-sm">让学员用自己的材料完成输出。</p></div></article>
  </div>
</div>
```

## ENT-COMPARE

```html
<div class="e-frame">
  <h2 class="e-title-lg">方案对比</h2>
  <div class="e-compare">
    <article class="e-block"><div class="num">A</div><h3>现状</h3><p>当前模式的问题和限制。</p></article>
    <div class="e-vrule"></div>
    <article class="e-block ink"><div class="num">B</div><h3>目标</h3><p>新模式带来的变化。</p></article>
  </div>
</div>
```

## ENT-DATA

```html
<div class="e-frame">
  <div class="e-split reverse">
    <div class="e-stack"><div class="e-kicker">DATA REPORT</div><h2 class="e-title-lg">关键指标结论</h2><p class="e-body">先给结论，再给支撑指标。</p></div>
    <div><div class="e-kpi">87<span class="unit">%</span></div><p class="e-body-sm">核心数字说明。</p></div>
  </div>
  <div class="e-data-grid">
    <div class="e-data-card"><div class="value">3.2x</div><div class="label">效率提升</div></div>
    <div class="e-data-card"><div class="value">42</div><div class="label">覆盖团队</div></div>
    <div class="e-data-card"><div class="value">12w</div><div class="label">处理样本</div></div>
  </div>
</div>
```

## ENT-IMAGE-TEXT

Every local image must include `data-image-slot`.

```html
<div class="e-split reverse">
  <figure class="e-image r-16x10" data-caption="IMAGE / SCREENSHOT">
    <img src="images/08-product.png" data-image-slot="ent-image-text-16x10" alt="产品截图">
  </figure>
  <div class="e-stack"><div class="e-kicker">IMAGE FIRST</div><h2 class="e-title-lg">先看图，再解释</h2><p class="e-body">文字只保留结论、观察点和讲师提示。</p></div>
</div>
```

## ENT-IMAGE-ANNOTATION

```html
<div class="e-frame">
  <h2 class="e-title-lg">图像注释页</h2>
  <div class="e-split reverse">
    <figure class="e-image r-16x9" data-caption="DIAGRAM SLOT">
      <img src="images/09-diagram.png" data-image-slot="ent-annotation-16x9" alt="流程图">
    </figure>
    <div class="e-stack">
      <article class="e-block"><div class="num">01</div><h3>入口位置</h3><p>先定位应该看哪里。</p></article>
      <article class="e-block accent"><div class="num">02</div><h3>关键变化</h3><p>解释图中最重要的差异。</p></article>
    </div>
  </div>
</div>
```

## ENT-CASE

```html
<div class="e-frame">
  <h2 class="e-title-lg">案例拆解</h2>
  <div class="e-case-grid">
    <article class="e-block"><div class="num">01</div><h3>背景</h3><p>业务上下文。</p></article>
    <article class="e-block ink"><div class="num">02</div><h3>问题</h3><p>原始困难。</p></article>
    <article class="e-block"><div class="num">03</div><h3>动作</h3><p>采取的关键步骤。</p></article>
    <article class="e-block accent"><div class="num">04</div><h3>结果</h3><p>可验证的变化。</p></article>
  </div>
</div>
```

## ENT-PRACTICE

```html
<div class="e-frame">
  <div class="e-row" style="justify-content:space-between"><h2 class="e-title-lg">课堂练习</h2><div class="e-tag ink">08 MIN</div></div>
  <p class="e-lead">请把一个复杂概念，改写成 3 步教学流程。</p>
  <div class="e-two">
    <div class="e-practice-zone"><span class="e-tag">YOUR FLOW</span><div class="e-lines"><span></span><span></span><span></span></div></div>
    <div class="e-practice-zone"><span class="e-tag line">PEER FEEDBACK</span><div class="e-lines"><span></span><span></span><span></span></div></div>
  </div>
</div>
```

## ENT-SUMMARY / ENT-CLOSING

```html
<div class="e-frame">
  <h2 class="e-title-xl">RECAP</h2>
  <div class="e-three">
    <article class="e-block"><div class="num">01</div><h3>强网格</h3><p>让信息快速定位。</p></article>
    <article class="e-block"><div class="num">02</div><h3>强对比</h3><p>只强调关键重点。</p></article>
    <article class="e-block ink"><div class="num">03</div><h3>强节奏</h3><p>讲解、案例、练习、复盘循环出现。</p></article>
  </div>
  <div class="e-accent-panel"><strong>NEXT ACTION</strong> / 输出下一步行动。</div>
</div>
```
