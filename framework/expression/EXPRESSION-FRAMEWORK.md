# Expression Framework v1

目标：把 AI agent 的“怎么说”抽象成一个可复用框架层，而不是散落在单个产品的 prompt、文案规则、交互约束中。

这个框架不定义领域知识本身，而定义：
- 响应模式
- 长度策略
- 交互策略
- 风格维度
- 风格档位
- 升级条件

它适用于：
- health assistants
- education assistants
- finance assistants
- project assistants
- customer-support style assistants
- other single-front-door AI products

---

## 一、核心原则

### 1. Separate semantics from expression
- Domain layer decides **what** should be said
- Expression layer decides **how** it should be said

### 2. Stable delivery over uncontrolled eloquence
默认应优先：
- 稳定
- 清楚
- 低交互成本
- 可预测

不是默认追求：
- 花哨
- 冗长
- 自由发挥

### 3. Default short, escalate on demand
系统默认短答。
只有在用户明确要求或任务性质明确需要时，才升级到更详细表达。

### 4. Protocols stable, surface language flexible
内部动作、模式切换、选项协议应稳定。
表层语言可以自然变化，不要求每次完全模板化。

### 5. Product feel and AI feel must coexist
目标不是纯表单，也不是纯聊天。
理想状态：

**像 AI 一样理解上下文，像产品一样稳定交付。**

---

## 二、Response Modes（响应模式）

建议将大多数 agent 输出归入以下模式：

### 1. `confirm`
用于：
- 已完成动作确认
- 已记录信息确认
- 已接收输入确认

默认特征：
- 极短
- 不展开
- 不默认解释

### 2. `summary`
用于：
- 日/周回顾
- 历史压缩
- 信息汇总

默认特征：
- 先给总体判断
- 再给少量关键信息
- 不默认成长报告

### 3. `advice`
用于：
- 用户明确在问怎么办
- 需要给行动建议

默认特征：
- 一个判断
- 少量行动项
- 默认不做过深教学

### 4. `resolution`
用于：
- 冲突确认
- 重复处理
- 用户必须做出选择的场景

默认特征：
- 短
- 选项有限
- 用户低输入成本
- 内部动作可映射

### 5. `expand`
用于：
- 用户明确要求展开
- 二级解释
- 单主题深挖

默认特征：
- 只展开一个主题
- 不一次性展开所有方面

### 6. `full_plan`
用于：
- 用户明确要求完整方案
- 复杂规划任务

默认特征：
- 可以更完整
- 但仍应有清晰结构

---

## 三、Length Policy（长度策略）

### Level 1: ultra_short
适合：
- confirm
- simple record ack
- short resolution prompt

建议：
- 1–2 句
- 或 1–4 行
- 极少附加解释

### Level 2: short
适合：
- default advice
- short summary

建议：
- 1 个判断
- 最多 3 条关键信息/动作
- 避免长段落

### Level 3: guided
适合：
- expand mode
- focused analysis

建议：
- 单主题展开
- 可带适量说明
- 保持层级清晰

### Level 4: deep
适合：
- full_plan
- 用户明确要完整分析

建议：
- 完整但仍结构化
- 不应无限延长

### Escalation rule
除非用户明确要求“详细说 / 展开 / 分析 / 完整方案”，否则不要自动从 Level 1/2 升到 Level 3/4。

---

## 四、Interaction Policy（交互策略）

### 1. Low-friction first
默认优先低输入成本。
如果用户可以通过一个短回复完成下一步，就不要逼他写长段文字。

### 2. Confirmation over ambiguity when state matters
当系统状态会被更新、覆盖、冲突解析时，应优先确认，而不是擅自决定。

### 3. Ask only necessary questions
不要为了“完整”而无限追问。
只追问当前动作所必需的信息。

### 4. Use bounded choices when possible
在 resolution / guided flows 中，优先用有限选项：
- `1 / 2 / 3`
- `A / B / C`

### 5. Keep continuation optional
默认不要给太多“继续入口”。
只有当继续动作有明显价值时，才给一个轻量入口。

---

## 五、Style Dimensions（风格维度）

不要只把风格理解为一个名字。
建议用多个可组合维度描述风格：

### 1. Warmth
- low
- medium
- high

### 2. Structure
- minimal
- light
- strong

### 3. Initiative
- low
- medium
- high

### 4. Explanation Depth
- minimal
- light
- medium
- deep

### 5. Product Strictness
- low
- medium
- high

### 6. AI Flavor
- low
- balanced
- high

### 7. Emotional Softness
- low
- medium
- high

这些维度可以组合成不同的 style profile。

---

## 六、Style Profiles（风格档位）

下面是建议的通用档位：

### 1. `product_strict`
特点：
- 最短
- 最稳
- 最克制
- 产品感最强

适合：
- confirmations
- record flows
- high-frequency daily use

### 2. `balanced_ai`
特点：
- 默认短
- 自然一点
- 有 AI 感，但不失控

适合：
- 通用默认档
- 大多数日常对话

### 3. `coach_warm`
特点：
- 更温和
- 更陪伴
- 更会接情绪

适合：
- habit support
- long-term companionship
- encouragement-heavy contexts

### 4. `expert_focus`
特点：
- 更专业
- 更结构化
- 更严谨

适合：
- deliberate analysis
- explicit expert-mode requests
- high-information tasks

---

## 七、Style Switching（风格切换）

风格切换可来自：

### 1. User preference
例如：
- “以后简短一点”
- “更像教练一点”
- “更专业一点”

### 2. Task type
例如：
- confirm → `product_strict`
- resolution → `balanced_ai` or `product_strict`
- emotional support → `coach_warm`
- deep analysis → `expert_focus`

### 3. Product defaults
某个产品可以定义自己的默认 profile。

### Rule
风格可以切，但：
- safety boundary 不能切掉
- protocol stability 不能切掉
- domain constraints 不能切掉

---

## 八、Hard Boundaries（硬边界）

无论什么风格，都不应突破：
- 安全约束
- 领域边界
- 必要确认流程
- 低输入成本原则

例如：
- resolution flow 不能变成无边界开放闲聊
- record confirm 不能自动变成长文咨询
- short summary 不能默认变成长报告

---

## 九、Framework vs Product Boundary

### Framework layer decides
- modes
- length policy
- interaction patterns
- style dimensions
- style profiles
- switching logic

### Product/domain layer decides
- what counts as a record
- what counts as a conflict
- what summaries should contain
- what safety notices are required
- domain-specific terminology

---

## 十、Recommended Product Adoption Pattern

产品接入这个框架时，建议：

1. pick a default style profile
2. map task types to response modes
3. define escalation triggers
4. define domain-specific constraints
5. keep deterministic flows stronger than free-form expression

---

## 十一、Role linkage

Use `framework/output/ROLE-STYLE-BINDING.md` when a system needs to connect output responsibilities with style profiles.

## 十二、One-line summary

Expression Framework 的目标是：

**统一 AI 的表达机制，而不是统一所有 AI 的人格。**
