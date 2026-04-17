# FitSync 状态模型规范 v1

目标：把 FitSync 从“若干 prompt + 若干文件”推进到“有明确状态边界的系统”。

---

## 一、状态分层总览

FitSync 的状态建议分成 4 层：

1. **Profile State（长期档案状态）**
2. **Workflow State（流程状态）**
3. **Record State（记录状态）**
4. **Turn State（当前轮对话状态）**

原则：
- 长期信息和短期流程不要混存
- 记录型数据和档案型数据不要混存
- 当前轮次临时状态不要直接污染长期档案

---

## 二、Profile State（长期档案状态）

作用：
保存可长期复用、相对稳定的用户画像。

建议文件：
- `data/users/<userKey>/profile.json`

### 建议结构
```json
{
  "userKey": "telegram_<userId>",
  "profileVersion": 1,
  "basic": {
    "displayName": "iceman",
    "sex": "男",
    "ageRange": "30–44",
    "age": 42,
    "heightCm": 170,
    "weightKg": 65,
    "targetWeightKg": 60
  },
  "goal": {
    "primary": "减脂",
    "secondary": ["睡眠改善", "体型优化"],
    "direction": "先减 2–3 kg"
  },
  "lifestyle": {
    "exerciseFreq": "1–2次",
    "sleepQuality": "一般",
    "dietType": "外卖为主"
  },
  "risk": {
    "healthFlag": "无明显不适",
    "conditions": []
  },
  "updatedAt": "2026-04-03T22:00:00+08:00"
}
```

### 适合放这里的信息
- 性别
- 年龄/年龄段
- 身高
- 当前体重
- 目标体重/目标方向
- 主要目标
- 长期生活方式基础项
- 慢病/长期风险基础项

### 不适合放这里的信息
- 今天午饭吃了什么
- 本轮建档做到哪一步
- 今天有没有训练
- 这轮对话里正在等用户回答什么

---

## 三、Workflow State（流程状态）

作用：
保存用户当前正在进行的流程，不属于长期画像。

建议文件：
- `data/users/<userKey>/intake-state.json`
- 后续可扩展：
  - `followup-state.json`
  - `meal-capture-state.json`

### 建议结构
```json
{
  "flow": "intake",
  "status": "in_progress",
  "step": "weightKg",
  "startedAt": "2026-04-03T22:00:00+08:00",
  "completedAt": null,
  "pendingQuestions": 3,
  "lastPromptKind": "fixed-choice",
  "lastPromptChoices": ["1A", "2B"]
}
```

### 适合放这里的信息
- 当前流程名（如 intake）
- 当前 step
- 流程是否完成/跳过
- 还剩几个问题
- 上一轮给了哪种选择题格式

### 原则
- 流程结束后可归档或清空
- 不要把流程状态长期残留在 profile 里

---

## 四、Record State（记录状态）

作用：
保存可回放、可追踪、会持续增长的时间序列记录。

建议文件：
- `meals.jsonl`
- `workouts.jsonl`
- `images.jsonl`
- `metrics.jsonl`
- `notes.jsonl`

### 1. meals.jsonl
保存饮食记录。

示例：
```json
{"ts":"2026-04-03T12:35:00+08:00","meal":"lunch","source":"image","summary":"米饭、鸡胸肉、青菜","estimatedCalories":520}
```

### 2. workouts.jsonl
保存训练记录。

示例：
```json
{"ts":"2026-04-03T20:40:00+08:00","type":"strength","durationMin":45,"notes":"上肢训练"}
```

### 3. images.jsonl
保存图片分类和识别摘要。

示例：
```json
{"ts":"2026-04-03T12:35:00+08:00","kind":"meal","summary":"鸡胸肉沙拉+半份米饭","source":"telegram"}
```

### 4. metrics.jsonl
保存体重/腰围/体脂等时间序列。

示例：
```json
{"ts":"2026-04-03T08:00:00+08:00","weightKg":64.8,"waistCm":83}
```

### 5. notes.jsonl
保存非结构化长期有用信息。

示例：
```json
{"ts":"2026-04-03T21:00:00+08:00","type":"preference","text":"不喜欢跑步，更能接受快走"}
```

### 原则
- Record State 只追加，不轻易覆盖
- 记录事实，不在记录层写长分析
- 分析放在总控或 summary 层完成

---

## 五、Turn State（当前轮对话状态）

作用：
保存当前这一轮消息处理时临时需要的上下文。

Turn State 不一定落盘，可以是运行时对象；如有必要也可短期落盘。

### 建议字段
```json
{
  "activeTopic": "fat_loss",
  "activeDomains": ["nutrition", "training"],
  "responseMode": "default-short",
  "requestedExpansion": null,
  "pendingTool": null,
  "pendingMeasurement": null,
  "selectedExperts": ["饮食营养师", "运动规划师"]
}
```

### 适合放这里的信息
- 当前用户到底在问什么主题
- 这一轮是默认短答还是二级展开
- 是否刚点了 `1/2/3`
- 当前轮要调用哪些专家

### 不建议长期保存
因为它容易污染长期档案。

---

## 六、状态读写顺序

推荐顺序：

### 收到消息时
1. 先读 Workflow State
2. 再读 Profile State
3. 再读最近的 Record State
4. 再生成当前 Turn State

### 处理完成后
1. 先更新 Workflow State（如果在流程中）
2. 再更新 Profile State（如果拿到稳定信息）
3. 再追加 Record State（如果新增餐食/训练/指标/图片记录）
4. 不把 Turn State 长期写入，除非确有必要

---

## 七、字段更新规则

### Profile State 更新规则
- 稳定信息覆盖旧值
- 不确定信息不要覆盖确定信息
- 显式用户更正优先级最高
- 长期画像更新要可解释

### Workflow State 更新规则
- 一个用户同一时间尽量只有一个主流程激活
- 流程完成后要及时关闭或清理
- 流程状态不要长期滞留

### Record State 更新规则
- 只追加，不改写旧记录
- 同一时刻的重复记录要去重
- 图片识别结果应与原始事件保持时间关联

---

## 八、多用户隔离规则

必须遵守：
- 只读取当前用户目录的数据
- 不跨用户读 profile / notes / meals / metrics
- 不把用户档案写进共享 profile / memory guidance files
- 总控回答中不得引用其他用户信息

---

## 九、状态优先级

当不同状态冲突时：

1. 当前用户显式新输入
2. Workflow State 当前步骤
3. Profile State 稳定档案
4. Record State 最近记录
5. 历史 notes

即：
- 眼前用户刚说的，优先于旧档案
- 当前流程，优先于历史记忆

---

## 十、下一步建议

按架构推进顺序：
1. 先把 intake_engine 全量切到多用户目录读写
2. 再定义 Profile Engine 的字段更新函数
3. 再定义 Record Engine 的记录写入协议
4. 最后再补自动化矩阵（什么事件触发什么工具）
