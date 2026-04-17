# Conversational Development Framework v1

目标：把“通过对话持续开发 framework 与 scenario”的工作方式，正式定义成一层可复用的方法框架。

这层的核心假设是：
- 对话不只是需求沟通工具
- 对话本身可以成为开发介质
- skill / scaffold / spec / generator 可以把对话转成可执行工程产物

---

## 一、核心定位

这不是运行时框架，而是**开发时框架**。

它解决的问题不是：
- 业务如何运行

而是：
- 业务如何被创造
- 框架如何被演进
- 非技术用户如何在 AI 引导下完成业务开发

---

## 二、核心原则

### 1. Conversation is a first-class development interface
开发入口不一定是代码，也可以是结构化对话。

### 2. Skills are development operators
skill 不只是运行时工具，也可以是开发时操作器。
例如：
- 创建 scenario
- 生成 spec
- 归类 framework / scenario 边界
- 生成 hooks / scripts skeleton
- 做迁移 / 重构 / 拆分

### 3. Scaffolds reduce blank-page cost
对话结果应尽快落成 scaffold，而不是停留在纯文本讨论。

### 4. Scenario-first still applies
即使在对话开发模式下，也应坚持：
- scenario-first
- framework-by-extraction
- framework evolves in response to scenario pressure

---

## 三、三层开发对象

## 1. Framework development
通过对话开发框架通用能力，例如：
- expression layer
- output responsibility layer
- style system
- builder layer

## 2. Scenario development
通过对话开发具体业务场景，例如：
- health assistant
- learning assistant
- finance assistant
- project assistant

## 3. Migration / refactor development
通过对话完成：
- 拆分
- 抽象
- 引用迁移
- compatibility 策略
- stub / cleanup 计划

---

## 四、Conversational Development Pipeline

推荐开发流：

```text
User idea
→ structured dialogue
→ checklist / clarifying questions
→ choose scope (framework or scenario)
→ generate scaffold
→ generate specs
→ generate runtime skeleton
→ review / align / refactor
→ commit
```

---

## 五、Builder Roles

为了让对话式开发更稳定，建议引入开发阶段角色：

### 1. Builder Guide
负责：
- 问关键问题
- 控制范围
- 降低输入门槛

### 2. Architect
负责：
- 判断边界
- 判断该进 framework 还是 scenario
- 识别抽象机会

### 3. Scaffolder
负责：
- 生成 starter template
- 生成目录骨架
- 生成 spec skeleton

### 4. Implementer
负责：
- 补 hooks / scripts / configs
- 完成具体实现

### 5. Refactor / Migration Operator
负责：
- 搬迁
- 对齐引用
- 审计兼容策略

---

## 六、Builder Skills 分类

## A. Framework Builder Skills
用于：
- 开发表达层
- 开发输出责任层
- 开发 style system
- 评估抽象边界

## B. Scenario Builder Skills
用于：
- 创建新业务场景
- 生成 scenario starter
- 生成场景 spec
- 生成 hooks / scripts skeleton

## C. Migration Skills
用于：
- split blueprint
- reference audit
- compatibility strategy
- stub candidate planning
- root cleanup plan

---

## 七、适合无基础用户的模式

如果目标用户是无基础用户，建议提供：

### 1. Checklist-driven dialogue
先通过问题把业务结构化。

### 2. Low-jargon mode
尽量少用：
- orchestration
- presenter
- artifact
- binding

改成更直白的问法。

### 3. Scaffold-first output
不要一上来给复杂架构图。
先给一个能继续改的第一版 scaffold。

### 4. AI-guided iteration
生成第一版后，再通过对话继续细化，而不是要求用户一次说全。

---

## 八、最小可用 Builder Layer

如果要做第一个可运行版本，建议最少包含：

1. `BUSINESS-ASSEMBLY-CHECKLIST.md`
2. `SCENARIO-STARTER-TEMPLATE.md`
3. `SCENARIO-BUILDER-PROMPT.md`
4. `PLACEMENT-RULES.md`
5. `CONVERSATIONAL-DEVELOPMENT-FRAMEWORK.md`

这五项组合起来，已经可以支持：
- 通过对话定义新业务
- 通过 AI 生成第一版场景工程

---

## 九、一句话总结

Conversational Development Framework 的目标是：

**把“通过对话造业务与演进框架”从一种临时工作方式，提升为正式的开发范式。**
