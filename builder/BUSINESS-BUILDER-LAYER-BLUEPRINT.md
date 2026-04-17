# Business Builder Layer Blueprint v1

目标：在 `framework/` 与 `scenario/` 之上，再补一层面向业务开发与 vibe coding 的 Builder Layer，降低“基于框架创建新业务”的门槛。

这层不是领域语义层，也不是框架内核层。
它的职责是：
- 帮用户理解如何基于框架造业务
- 把抽象框架转成可装配流程
- 给 AI / 人类一个更低门槛的业务创建入口

---

## 一、Builder Layer 的定位

当前已有两层：

### 1. Framework Layer
负责：
- expression
- output responsibility
- style system
- generic patterns

### 2. Scenario Layer
负责：
- 业务语义
- hooks / scripts / locales / data
- scenario-specific specs

### 3. Builder Layer（新增）
负责：
- 如何从 0 到 1 创建一个新 scenario
- 如何让无基础用户也能通过 AI 引导完成业务脚手架生成
- 如何让框架变成“可用来造东西”的系统，而不只是“可阅读的系统”

---

## 二、Builder Layer 解决的问题

如果没有 Builder Layer，用户会面对：
- 文档很多
- 层次很多
- 不知道先填什么
- 不知道什么放 framework，什么放 scenario
- 不知道先写角色还是先写 hooks
- 不知道如何把想法变成可运行 scaffold

Builder Layer 的目标就是把这些问题收成一条可执行路径。

---

## 三、Builder Layer 的核心组件

## 1. Scenario Starter Template
给每个新业务一个最小起步骨架。

建议结构：

```text
scenario/<name>/
  product/
    AGENTS.md
    PRODUCT-POSITIONING.md
  specs/
    DOMAIN-MODEL.md
    TASK-MAPPING.md
    OUTPUT-MAPPING.md
    SAFETY-BOUNDARY.md
  runtime/
    hooks/
    scripts/
  locales/
```

作用：
- 帮用户先站上一个最小可运行骨架
- 不必从空目录开始发明结构

---

## 2. Business Assembly Checklist
给业务开发一个“按项填写”的流程。

建议最小问题集：
1. 这是什么业务？
2. 主要用户是谁？
3. 这是记录型、咨询型，还是混合型产品？
4. 需要哪些核心任务？
5. 默认风格是什么？
6. 哪些流程必须 deterministic？
7. 哪些地方允许 AI 自由发挥？
8. 有哪些风险边界？
9. 需要哪些 summaries？
10. 需要哪些 records / states？

作用：
- 把模糊想法压成结构化输入

---

## 3. Builder Prompt / Scenario Builder Prompt
这是给 AI 的引导提示。

作用：
- 让大模型知道当前不是在普通聊天，而是在帮助用户“搭建一个业务场景”
- 让模型知道如何使用 framework / scenario 边界
- 让模型避免把 scenario-specific 逻辑错误塞进 framework

Builder Prompt 至少要约束：
- 先问关键问题
- 不要一次生成过多细节
- 先出最小 scaffold
- framework only by extraction
- 不要为通用而通用

---

## 4. Scenario Generator Flow
把“用户想法”转成“第一版业务工程”的生成流。

建议流程：

```text
User idea
→ Builder checklist answers
→ task classification
→ choose starter template
→ generate scenario scaffold
→ fill specs
→ generate runtime skeleton
→ iterate with user
```

作用：
- 让 scenario 创建变成流程，而不是纯手工拼文件

---

## 5. Placement Rules
这是 Builder Layer 非常关键的一部分。

它要回答：
- 这个能力放 framework 还是 scenario？
- 现在就抽象，还是先留业务层？
- 什么时候该升格为 framework？

也就是把前面形成的原则产品化：
- scenario-first
- framework-by-extraction
- framework evolves in response to scenario pressure

---

## 四、目标用户分层

Builder Layer 不只服务一种人。

### 1. Creator with AI support
有想法，但不会系统设计。
依赖 AI 帮忙搭框架。

### 2. Semi-technical builder
懂一些技术，但不想从零设计架构。
希望快速拼装业务。

### 3. Non-technical vibe coder
几乎不写代码，主要通过描述需求 + AI 迭代完成业务原型。

### 结论
Builder Layer 应先优先服务：
- 1 和 2
再逐步降低门槛服务 3。

---

## 五、从现在到目标的推荐阶段

## Phase 1：Builder Docs
先把 Builder Layer 文档层补出来：
- Builder blueprint
- starter template spec
- assembly checklist
- builder prompt spec

## Phase 2：Scenario Starter
做一个最小 scenario starter 样本。

## Phase 3：Builder Prompting Flow
让 AI 能根据 checklist 自动生成新 scenario 第一版。

## Phase 4：Interactive Builder
把创建新业务变成对话式流程。

## Phase 5：Low-code / vibe coding mode
让无基础用户通过更少术语、更少文件操作完成业务搭建。

---

## 六、当前建议的下一步产物

如果要继续推进 Builder Layer，建议优先新增：

1. `SCENARIO-STARTER-TEMPLATE.md`
2. `BUSINESS-ASSEMBLY-CHECKLIST.md`
3. `SCENARIO-BUILDER-PROMPT.md`
4. `PLACEMENT-RULES.md`
5. `BUILDER-AWARE-HUMAN-LIKE-MODEL.md`

这几份文件会构成第一版 Builder Layer 的最小可用集。

---

## 七、一句话总结

Builder Layer 的目标不是再抽象一层，而是：

**让别人真的能基于你的 framework 造业务。**
