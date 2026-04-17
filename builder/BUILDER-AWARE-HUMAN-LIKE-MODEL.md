# Builder-aware Human-like Model v1

目标：让 Builder Layer 在生成新业务场景时，不只是生成“能跑的业务 scaffold”，而是默认生成更符合 Human-like AI Assistant Model 五层能力的业务骨架。

这意味着 Builder 不只是搭目录、写模板，
还要在生成阶段就考虑：
- 理解力
- 专业组织力
- 适配力
- 可靠性
- 边界感

---

## 一、核心原则

Builder 生成一个新业务时，不应只回答：
- 它要有哪些功能？

还应同时回答：
- 它如何理解用户？
- 它如何组织问题与输出？
- 它如何适配雇主？
- 它如何保持稳定交付？
- 它如何处理边界、隐私、不完整输入？

---

## 二、Builder 需要默认考虑的五层

## 1. Understand
Builder 应帮助新场景明确：
- 是否需要 scene understanding
- 哪些输入不能只靠关键词识别
- 哪些地方要先解释场景再动作

## 2. Orchestrate
Builder 应帮助新场景明确：
- 是否需要 author / composer / presenter
- 是否需要专家协同
- 是否需要 summary / resolution / advice 的分工

## 3. Adapt
Builder 应帮助新场景明确：
- 默认 style profile
- 是否需要风格切换
- 是否需要长期偏好持久化

## 4. Reliable Delivery
Builder 应帮助新场景明确：
- 哪些路径必须 deterministic
- 哪些输出必须短、稳、可预期
- 哪些地方需要 final delivery rules

## 5. Boundary & Trust
Builder 应帮助新场景明确：
- 哪些问题敏感
- 哪些地方要少问
- 不完整输入下如何 safe fallback
- 哪些信息不应自动长期沉淀

---

## 三、对 Builder 的要求

Builder 生成新场景时，默认至少应产出这些考虑：

1. 默认风格建议
2. deterministic / freeform 分界
3. 基本 output responsibility 提示
4. 初步边界 / safe fallback 提示
5. 是否需要 interpretation / clarification / profile archive 机制

---

## 四、与 Scenario Builder 的关系

Scenario Builder 不应只生成：
- `DOMAIN-MODEL.md`
- `TASK-MAPPING.md`
- `SAFETY-BOUNDARY.md`

还应逐步考虑生成或提示：
- output mapping
- style choice
- deterministic-first paths
- clarification threshold points
- profile archive candidates

---

## 五、一句话总结

Builder-aware Human-like Model 的目标是：

**让 Builder 生成的不是“会跑的功能体”，而是更接近“值得长期托付的助理雏形”。**
