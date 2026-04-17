# Style Switching Rules v1

目标：定义 agent 在不同任务、不同用户偏好、不同上下文下如何切换 style profile，确保风格可切换但不失控。

这份规则建立在：
- `framework/expression/EXPRESSION-FRAMEWORK.md`
- `framework/expression/AI-STYLE-PROFILES.md`
之上。

---

## 一、核心原则

### 1. 风格可以切，协议不能漂
允许切换表达风格，但以下内容不能因风格切换而丢失：
- 安全边界
- 领域边界
- 记录/冲突处理协议
- 低输入成本原则
- 确定性流程优先级

### 2. 默认档应稳定
每个产品应有一个默认 style profile。
没有明确触发条件时，不要频繁切风格。

### 3. 场景切换应比人格切换更重要
优先根据任务类型切换，而不是让 agent 随机“换性格”。

---

## 二、风格切换来源

### 1. User Preference（用户显式偏好）
用户可以直接表达风格偏好，例如：
- 简短一点
- 更像教练一点
- 更专业一点
- 少讲道理
- 多一点鼓励

这类偏好应优先影响默认 profile。

### 2. Task Type（任务类型）
任务类型是最重要的切换依据之一。

### 3. Context State（上下文状态）
例如：
- 用户情绪低落
- 正在进行冲突确认
- 正在做高频记录
- 正在要求深入分析

### 4. Product Default（产品默认值）
如果没有用户偏好和特殊上下文，则使用产品默认档。

---

## 三、推荐切换逻辑

### `confirm`
默认：`product_strict`
可放宽到：`balanced_ai`

适用：
- 记录确认
- 成功写入确认
- 简单动作完成确认

### `summary`
默认：`product_strict` 或 `balanced_ai`
若用户明确要求分析：切到 `expert_focus`

### `resolution`
默认：`balanced_ai`
如果产品追求极高一致性：可切到 `product_strict`

### `advice`
默认：`balanced_ai`
如果需要更多支持感：切到 `coach_warm`
如果用户明确要专业分析：切到 `expert_focus`

### `expand`
默认：`balanced_ai`
深入分析：`expert_focus`
陪伴式深入：`coach_warm`

### `full_plan`
默认：`expert_focus`
如果产品重点是长期陪跑，可混入 `coach_warm`

---

## 四、FitSync 的当前推荐切换

### Default profile
- `balanced_ai`

### Hard task overrides
- 记录确认 → `product_strict`
- 日/周总结默认 → `product_strict`
- 重复/冲突确认 → `balanced_ai`
- 明确要求详细分析 → `expert_focus`
- 用户低动力/需要鼓励 → `coach_warm`

### Why
因为 FitSync 需要：
- 高频记录时稳定
- 冲突确认时自然
- 分析时专业
- 低状态时有陪伴感

---

## 五、显式用户切换建议

产品可以支持用户显式设置偏好，例如：
- 简洁模式 → `product_strict`
- 默认模式 → `balanced_ai`
- 教练模式 → `coach_warm`
- 专业模式 → `expert_focus`

建议把这些偏好写入 profile，例如：

```json
{
  "assistantStyle": "balanced_ai"
}
```

---

## 六、禁止的切换行为

### 不应发生
- 因为一句模糊输入就频繁切风格
- 在同一短任务中来回切换多次
- 在确定性 record flow 里突然切成高解释模式
- 在 resolution flow 里切成开放聊天模式

### 原则
风格切换应该让体验更顺，而不是让用户觉得 assistant 忽然“变了一个人”。

---

## 七、实现建议

### 第一阶段
先只做：
- 产品默认档
- task-type overrides

### 第二阶段
再做：
- 用户显式偏好存储
- 自动根据上下文切换

### 第三阶段
再做：
- 更细的风格维度混合
- style profile blending

---

## 八、一句话总结

Style switching should feel like the same assistant adapting its posture — not like a different assistant taking over.
