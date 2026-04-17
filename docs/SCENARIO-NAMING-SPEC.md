# Scenario Naming Spec v1

目标：规范 scenario 的命名、slug、display name 和元数据，避免场景目录直接使用过长自然语言句子，影响工程可维护性。

---

## 一、核心原则

### 1. Display name 和 filesystem slug 分离
- `displayName`：给人看，可自然、可中文
- `scenarioSlug`：给文件系统和工程路径用，应稳定、短、可维护

### 2. 目录名应优先稳定，不优先自然语言完整表达
scenario 目录不应直接使用过长描述句作为文件夹名。

### 3. 场景元数据应显式保存
每个 scenario 建议保存自己的基础元数据，避免只靠目录名推断。

---

## 二、推荐字段

建议每个 scenario 至少有：

```json
{
  "scenarioSlug": "study-buddy",
  "displayName": "Study Buddy",
  "createdAt": "2026-04-06T00:00:00Z",
  "productType": "hybrid",
  "defaultStyle": "balanced_ai"
}
```

---

## 三、slug 规则

### 推荐
- 小写
- kebab-case
- 尽量英文或稳定拼写
- 尽量 2–4 个词
- 避免过长

### 不推荐
- 直接使用完整自然语言句子
- 使用大量空格、标点或不稳定符号
- 混入太多解释性文字

---

## 四、Builder 建议

### 如果用户提供了明确名称
优先生成：
- `displayName` = 用户原名称
- `scenarioSlug` = 稳定 slug

### 如果用户只提供了业务描述
Builder 应：
1. 保留原描述作为业务定义
2. 自动生成较短的 `scenarioSlug`
3. 如有必要再提示用户确认 slug

---

## 五、当前建议

Builder 生成场景时：
- 目录使用 `scenarioSlug`
- 文件内部保留 `displayName`
- 在 scenario 根目录写一个 `SCENARIO-METADATA.json`

---

## 六、一句话总结

Scenario 名称应该：

**对人友好地展示，对工程稳定地落盘。**
