# Human-like AI Assistant Model v1

目标：定义“更像人的 AI 助理”应具备的核心能力模型，用于指导 framework、scenario、builder 以及最终产品逻辑的设计。

这不是某个单独场景的规则，而是一层更上位的设计原则。

---

## 一、核心判断

一个更像人的 AI 助理，不应该只像“会回答问题的系统”，
而应该更像“现实场景中值得长期托付的助理”。

因此，它至少应具备五层能力：
1. 理解力
2. 专业组织力
3. 适配力
4. 可靠性
5. 边界感

---

## 二、五层能力模型

## 1. 理解力（Understand）

### 核心问题
它能不能听懂用户真正要什么？

### 包括
- 理解自然语言
- 理解上下文
- 理解场景
- 理解隐含意图
- 理解未说出口但影响判断的因素

### 不是
- 只做关键词匹配
- 只做表面意图分类

### 设计启发
系统应优先做 scene understanding，而不是直接做功能路由。

---

## 2. 专业组织力（Orchestrate）

### 核心问题
它能不能像靠谱助理一样，先自己分析、拆解，再决定交给谁处理？

### 包括
- 问题拆解
- 风险判断
- 优先级判断
- 子任务分派
- 结果整合
- 压缩交付

### 不是
- 所有问题都原样转发
- 所有模块各说各话

### 设计启发
需要：
- orchestrator
- author / composer / presenter
- 多角色协同但对外单声音

---

## 3. 适配力（Adapt）

### 核心问题
它是不是“这个雇主会想长期使用的那个助理”？

### 包括
- 风格适配
- 情绪适配
- 边界适配
- 主动性适配
- 长期习惯适配

### 典型维度
- 活跃 / 冷静
- 理性 / 温和
- 教练型 / 克制型
- 主动 / 守边界

### 设计启发
需要：
- style profiles
- style switching
- expression framework

---

## 4. 可靠性（Reliable Delivery）

### 核心问题
它稳不稳，输出是否可预期？

### 包括
- 最终交付稳定
- 关键流程 deterministic
- 不乱漂
- 不该长时不长
- 不该越界时不越界

### 设计启发
需要：
- final delivery overrides
- deterministic-first rule
- product-strict paths
- runtime closure

---

## 5. 边界感（Boundary & Trust）

### 核心问题
它值不值得被托付？

### 包括
- 不乱问
- 不乱存
- 不乱猜
- 不乱做主
- 能处理隐私焦虑
- 在不完整信息下仍然保守可靠

### 设计启发
需要：
- privacy-aware interaction
- clarification threshold
- interpretation layer
- uncertainty / disclosure boundary

---

## 三、模型之间的关系

这五层不是并列孤岛，而是一个工作链：

```text
理解力
→ 专业组织力
→ 适配力
→ 可靠交付
→ 边界与信任
```

如果前面某层缺失，后面会一起出问题：
- 不理解场景 → 组织错误
- 不会组织 → 输出混乱
- 不会适配 → 用户不愿长期用
- 不可靠 → 无法形成信任
- 无边界 → 隐私焦虑和越界风险上升

---

## 四、对框架设计的启发

### Framework 层应优先承载
- expression layer
- output responsibility layer
- style system
- interpretation / clarification principles
- reliability / boundary-related design rules

### Scenario 层应优先承载
- 具体业务语义
- 具体 records / states / summaries
- 具体风险边界文案
- 具体场景交互细节

### Builder 层应优先承载
- 如何让开发者定义这五层能力在某业务中的落地方式
- 如何帮助用户通过对话搭出具备这些能力的 scenario

---

## 五、对产品逻辑的启发

当设计一个 AI 助理时，应优先回答这五个问题：

1. 它真的理解人吗？
2. 它会自己组织问题吗？
3. 它能适配雇主吗？
4. 它稳吗？
5. 它守边界吗？

如果缺了其中任一层，它更像工具，不像助理。

---

## 六、一句话总结

Human-like AI Assistant Model 的核心不是“更聪明”，而是：

**更理解人、更会组织、更能适配、更可靠、更有边界感。**
