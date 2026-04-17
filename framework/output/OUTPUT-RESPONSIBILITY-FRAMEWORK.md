# Output Responsibility Framework v1

目标：定义一个通用输出责任范式，明确在多层 agent / multi-expert / product-style 系统中，谁负责内容生成，谁负责内容压缩，谁负责最终对外交付。

这个框架用于解决：
- 专家直接对外说话导致风格割裂
- 总控把专家原文拼接出去
- 数据分析结果原样外发导致过长
- 内容责任和表达责任混在一起

---

## 一、核心原则

### 1. Separate content from delivery
- Content production 决定“说什么”
- Delivery 决定“怎么说”

### 2. Do not let authors publish raw output by default
默认情况下，作者层（author layer）不应直接对外裸出原始内容。
通常应经过压缩和呈现层。

### 3. Composition is a first-class responsibility
“选哪些点进入最终输出”本身就是一个独立职责，不能等同于作者职责，也不能等同于最终表达职责。

### 4. Final user-facing output must feel unified
即使内部有多个角色，用户最终看到的也应是一个统一产品输出，而不是多个人各说一段。

---

## 二、三层责任模型

## 1. Author
### Responsibility
- 产出原始内容骨架
- 提炼事实
- 提炼趋势
- 提炼判断
- 提炼风险点
- 提炼候选建议

### Question it answers
**What should be said?**

### Typical examples
- data_analyst
- nutrition_expert
- training_expert
- sleep_expert
- metric_state_resolver

### Output artifact examples
- facts
- insights
- warnings
- candidate actions
- unresolved questions

---

## 2. Composer
### Responsibility
- 合并多个 author 输出
- 去重
- 排优先级
- 选保留点
- 决定 response mode
- 压缩成可交付版本的内容骨架

### Question it answers
**Which parts should survive into the final reply?**

### Typical examples
- orchestrator synthesis layer
- summary layer
- resolution layer
- short-answer compressor

### Output artifact examples
- selected_points
- priority_order
- response_mode
- dropped_points
- escalation_decision

---

## 3. Presenter
### Responsibility
- 最终对外表达
- 决定长度
- 决定结构
- 决定语气
- 决定是否给选项 / continuation
- 保持统一对外声音

### Question it answers
**How should it be delivered to the user?**

### Typical examples
- product_strict presenter
- balanced_ai presenter
- coach_warm presenter
- expert_focus presenter

### Output artifact examples
- final text
- formatting choice
- tone choice
- style profile used

---

## 三、Framework Pipeline

推荐默认流水线：

```text
Task
→ Role Assignment
→ Author Output(s)
→ Composer Output
→ Presenter Output
→ Final Reply
```

### Why this matters
这样可以确保：
- 专家内容不会直接裸出
- 多源内容会被压缩
- 最终表达可由统一 style 系统控制

---

## 四、Artifacts by Layer

### Author artifacts
建议字段示例：
- `facts`
- `insights`
- `warnings`
- `candidateActions`
- `confidence`

### Composer artifacts
建议字段示例：
- `responseMode`
- `selectedPoints`
- `priorityOrder`
- `suppressedPoints`
- `needExpansion`

### Presenter artifacts
建议字段示例：
- `styleProfile`
- `lengthLevel`
- `finalMessage`
- `structureMode`

---

## 五、Responsibility Rules

### Rule 1
Authors produce content, but should not decide final delivery by default.

### Rule 2
Composers decide what survives, but should not create new domain facts.

### Rule 3
Presenters decide expression, but should not invent expert conclusions.

### Rule 4
If multiple authors are involved, composer is mandatory.

### Rule 5
If user-facing output must be short/stable/product-like, presenter must follow the expression framework and style binding rules.

---

## 六、Example Mappings

## Example 1: Week Summary
- Author: `data_analyst`
- Composer: `summary_layer`
- Presenter: `product_strict`

### Meaning
- 数据分析师负责洞察
- summary layer 负责压缩
- presenter 负责短版产品交付

---

## Example 2: Duplicate Metric Resolution
- Author: `metric_state_resolver`
- Composer: `resolution_layer`
- Presenter: `balanced_ai`

### Meaning
- 冲突规则由 resolver 判断
- resolution layer 负责组织成有限选项
- presenter 负责自然但克制地对外表达

---

## Example 3: Default Advice
- Author: `orchestrator` (+ optional experts)
- Composer: `orchestrator`
- Presenter: `balanced_ai`

---

## Example 4: Deep Analysis
- Author: corresponding experts
- Composer: `orchestrator`
- Presenter: `expert_focus`

---

## 七、Link to Style System

当系统需要决定某个 responsibility layer 用什么风格时，应参考：
- `framework/expression/EXPRESSION-FRAMEWORK.md`
- `framework/expression/AI-STYLE-PROFILES.md`
- `framework/expression/STYLE-SWITCHING-RULES.md`
- `framework/output/ROLE-STYLE-BINDING.md`

也就是：
- responsibility 决定职责
- style 决定姿态
- binding 决定哪些姿态适合哪些职责

---

## 八、Framework Boundary

### This framework should define
- output roles
- output artifacts
- composition requirements
- delivery responsibilities

### This framework should not define
- health-specific rules
- nutrition-specific semantics
- training-specific semantics
- domain-specific safety copy

这些属于 domain pack。

---

## 九、Adoption Pattern

产品接入时建议：
1. 先定义 task → roles 映射
2. 再定义 role → style binding
3. 最后定义 mode/profile delivery rules

不要反过来直接从“我想让它怎么说”开始。

---

## 十、Product mapping

When applying this framework inside a concrete product, add a task-level mapping file.
For FitSync, use `FITSYNC-OUTPUT-RESPONSIBILITY-MAPPING.md`.

## 十一、一句话总结

Output Responsibility Framework 的目标是：

**把“谁负责内容、谁负责压缩、谁负责表达”从隐式经验，变成显式框架。**
