# Role-Style Binding v1

目标：定义 Output Roles 与 Style Profiles 之间的绑定关系，明确每个角色默认用什么风格、允许切到什么风格、哪些任务可以覆盖默认风格。

这份规范建立在：
- `framework/output/OUTPUT-RESPONSIBILITY-FRAMEWORK.md`
- `framework/expression/EXPRESSION-FRAMEWORK.md`
- `framework/expression/AI-STYLE-PROFILES.md`
- `framework/expression/STYLE-SWITCHING-RULES.md`
之上。

---

## 一、核心原则

### 1. Roles define responsibility
Role 决定这个节点负责什么：
- author
- composer
- presenter

### 2. Styles define posture
Style 决定这个节点以什么姿态呈现：
- `product_strict`
- `balanced_ai`
- `coach_warm`
- `expert_focus`

### 3. Binding defines allowed behavior
Binding 决定：
- 某个 role 默认是什么风格
- 某个 role 可以切到哪些风格
- 哪些风格不适合该 role

### 4. Task overrides outrank role defaults
如果任务场景需要，任务级别的 override 可以覆盖 role 默认风格。

---

## 二、Binding Model

每个 role 建议定义：
- `defaultStyle`
- `allowedStyles`
- `disallowedStyles`
- `taskOverrides`

---

## 三、Recommended Role Bindings

## 1. `data_analyst`
### Responsibility
- 提炼趋势
- 提炼波动
- 提炼连续性
- 产出数据洞察

### Default style
- `expert_focus`

### Allowed styles
- `expert_focus`
- `product_strict`

### Disallowed / discouraged
- `coach_warm`

### Why
数据分析角色可以克制、结构化，也可以被压成短版；但不应默认带强陪伴感。

---

## 2. `nutrition_expert`
### Responsibility
- 产出饮食判断
- 产出饮食建议候选

### Default style
- `balanced_ai`

### Allowed styles
- `balanced_ai`
- `expert_focus`
- `coach_warm`

### Discouraged
- `product_strict`（除非只是确认/极短结论）

---

## 3. `training_expert`
### Responsibility
- 产出训练判断
- 产出训练建议候选

### Default style
- `balanced_ai`

### Allowed styles
- `balanced_ai`
- `expert_focus`
- `coach_warm`

---

## 4. `sleep_expert`
### Responsibility
- 产出睡眠/恢复判断
- 给出恢复方向

### Default style
- `balanced_ai`

### Allowed styles
- `balanced_ai`
- `coach_warm`
- `expert_focus`

---

## 5. `summary_layer`
### Responsibility
- 压缩多源内容
- 选点
- 排序
- 压成默认层

### Default style
- `product_strict`

### Allowed styles
- `product_strict`
- `balanced_ai`

### Discouraged
- `coach_warm`
- `expert_focus`（除非明确要求展开分析）

### Why
summary layer 的职责是压缩和收口，不是放大内容。

---

## 6. `resolution_layer`
### Responsibility
- 识别冲突
- 生成有限选项
- 引导用户低成本确认

### Default style
- `balanced_ai`

### Allowed styles
- `balanced_ai`
- `product_strict`

### Discouraged
- `expert_focus`
- `coach_warm`

### Why
冲突确认可以自然一点，但不应过度分析或过度情绪化。

---

## 7. `orchestrator`
### Responsibility
- 总控
- 路由
- 合并多个来源
- 给出默认咨询层回复

### Default style
- `balanced_ai`

### Allowed styles
- `balanced_ai`
- `expert_focus`
- `coach_warm`
- `product_strict`（当任务本身强制）

### Why
总控需要最强的适配能力，但仍应受任务约束。

---

## 8. `presenter`
### Responsibility
- 最终对外表达
- 控制长度/结构/语气
- 对外统一声音

### Default style
- 由任务决定，不固定

### Allowed styles
- `product_strict`
- `balanced_ai`
- `coach_warm`
- `expert_focus`

### Rule
Presenter 是最典型的任务覆盖位点。
它不应执着于自己的默认风格，而应服从任务映射。

---

## 四、Task Override Examples

### 1. Week summary
- Author: `data_analyst` → `expert_focus`
- Composer: `summary_layer` → `product_strict`
- Presenter: `product_strict`

### 2. Duplicate metric resolution
- Author: `resolution_layer` / metric resolver → `product_strict` or `balanced_ai`
- Composer: `resolution_layer` → `balanced_ai`
- Presenter: `balanced_ai`

### 3. Default health advice
- Author: `orchestrator` + optional expert
- Composer: `orchestrator`
- Presenter: `balanced_ai`

### 4. Explicit detailed analysis
- Author: corresponding experts → `expert_focus`
- Composer: `orchestrator`
- Presenter: `expert_focus`

---

## 五、Binding Rules

### Rule 1
If a role's default style conflicts with the task's expected delivery mode, task override wins.

### Rule 2
Presenter style must align with task mapping, not with author preference.

### Rule 3
Summary-related delivery should usually be stricter than summary-related authorship.

### Rule 4
Resolution-related delivery should be more bounded than ordinary advice.

---

## 六、FitSync Immediate Guidance

当前建议：
- `data_analyst` 默认更像 `expert_focus`
- `summary_layer` 默认更像 `product_strict`
- `resolution_layer` 默认更像 `balanced_ai`
- `orchestrator` 默认更像 `balanced_ai`
- 最终 presenter 按 `FITSYNC-EXPRESSION-MAPPING.md` 覆盖选择

---

## 七、一句话总结

Roles decide responsibility. Styles decide posture. Bindings decide which postures are valid for each responsibility.
