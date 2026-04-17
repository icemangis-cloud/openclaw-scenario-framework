# Interpretation Layer Spec v1

目标：定义一层通用的“解释层”，用于在用户输入存在文化、时间、语言、地区、习惯差异时，先做合理推断，再在必要时确认，并把结果持久化成用户偏好。

核心思想：

**不是把所有规则预先写死，而是：推断 + 必要时确认 + 持久化偏好。**

---

## 一、为什么需要 Interpretation Layer

很多业务问题不是“内容识别错”，而是“解释规则错”。

例如：
- 一周从周一开始还是周日开始
- “这周”怎么定义
- “今晚”算今天还是明天
- 24 小时制还是 12 小时制
- 餐次如何划分
- 某个表达是文化默认还是用户个人习惯

如果完全写死：
- 太僵硬
- 覆盖不全
- 很难适应跨文化 / 跨语言 / 跨地区用户

---

## 二、核心原则

### 1. Infer first
先根据上下文做高概率推断。

### 2. Ask only when ambiguity matters
只有在歧义会明显影响结果时，才追问或显式说明。

### 3. Persist once known
一旦用户明确表达偏好，或系统已有高置信结果，就持久化，不要反复猜。

### 4. Prefer low-friction clarification
优先用最小交互成本澄清，不要为了“精确”让用户每次都填表。

---

## 三、解释层处理对象

## 1. Calendar conventions
- weekStartsOn
- weekend definition
- time window boundaries
- “这周 / 上周 / 本周末”解释

## 2. Time conventions
- timezone
- 24h vs 12h
- local midnight boundary

## 3. Cultural defaults
- meal naming
- daily routine assumptions
- workweek assumptions
- phrasing defaults

## 4. User-specific habits
- personal weekly rhythm
- preferred summary period
- personal terminology

---

## 四、解释层优先级

建议优先级：

```text
user explicit preference
> persisted preference
> high-confidence inference
> domain default
> global fallback
```

说明：
- 用户明确说过的，优先级最高
- 已存档偏好优先于新的模糊推断
- 高置信推断优先于通用 domain 默认
- 如果都没有，再走全局 fallback

---

## 五、信息来源

Interpretation Layer 可以从这些来源推断：

### 1. User explicit input
例如：
- “我习惯周日开周”
- “以后按美式周历来算”

### 2. Persisted preference
例如 profile 里的：
- locale
- timezone
- weekStartsOn
- timeFormat

### 3. System context
例如：
- 当前会话时区
- surface / channel
- account region

### 4. Language / expression clues
例如：
- 中文语境更可能周一开周
- 英文 + US 语境更可能周日开周

### 5. Domain defaults
例如 FitSync 可定义：
- zh-CN + Asia/Shanghai 默认 weekStartsOn = monday

---

## 六、处理流程

推荐流程：

```text
Need interpretation
→ gather context
→ infer candidate default
→ check ambiguity impact
→ if low impact: proceed silently
→ if meaningful ambiguity: clarify briefly
→ persist confirmed/preferred result
```

---

## 七、确认策略

### 什么时候可以不问
- 推断置信度高
- 即使错了也不会严重影响体验
- 用户历史偏好已稳定

### 什么时候应该问 / 说明
- 会直接影响 summary 范围
- 会改变数据解释
- 会影响用户理解结果
- 高风险误解可能出现

### 推荐形式
不是每次都直接问：
- “请设置你的周起始日”

而是更轻的形式：
- “我先按周一到周日帮你收这周。”
- “我先按你本地时间来算今天。”

如果用户纠正，再持久化。

---

## 八、持久化建议

建议把解释结果放进用户偏好，例如：

```json
{
  "locale": "zh-CN",
  "timezone": "Asia/Shanghai",
  "weekStartsOn": "monday",
  "timeFormat": "24h"
}
```

---

## 九、FitSync 当前建议

对 FitSync，当前最值得先纳入解释层的是：

### 第一批
- `weekStartsOn`
- `timezone`
- `timeFormat`

### 第二批
- meal naming conventions
- summary period defaults
- weekend / workday assumptions
- festival / social / religious meal context
- traditional dish interpretation

---

## 十、一句话总结

Interpretation Layer 的目标是：

**让系统先理解用户使用的是哪套默认解释规则，而不是直接把所有文化规则写死。**
有文化规则写死。**
