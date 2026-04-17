# Placement Rules v1

目标：定义在 Builder Layer / Framework / Scenario 三层协同下，某个能力、规则、文件、实现，应该放在 framework 还是 scenario，以及什么时候才应该从 scenario 升格到 framework。

这份规则的作用是避免两种常见问题：
1. 过早抽象，把场景逻辑错误塞进 framework
2. 长期不抽象，让 framework 一直长不出来

---

## 一、核心原则

### 1. Scenario-first
新需求、新规则、新实现，默认先放在 scenario。

### 2. Framework-by-extraction
只有在 scenario 压力下，发现明显共性能力时，才抽到 framework。

### 3. Framework only evolves in response to scenario pressure
framework 不主动发明需求。
framework 的演进，应该由真实场景反复暴露的共性问题推动。

### 4. Product semantics stay in scenario
和具体业务语义强绑定的内容，默认留在 scenario。

### 5. Generic mechanism goes to framework
和业务无关、可被多个场景复用的机制，才适合进入 framework。

---

## 二、默认放置规则

## 放到 Scenario 的典型内容
- 业务对象定义
- records / states 的业务语义
- summary 应展示哪些业务信息
- 具体专家角色与职责
- hooks / scripts / locales / data 的场景实现
- 具体安全边界文案
- 产品文案与场景交互细节

### FitSync 例子
- `RECORD-TYPE-RULES.md`
- `SUMMARY-SPEC.md`
- `METRICS-ADD-SPEC.md`
- `MEAL-ADD-SPEC.md`
- `WORKOUT-ADD-SPEC.md`
- `scripts/*.py`
- `hooks/*`

---

## 放到 Framework 的典型内容
- 表达机制
- 风格档位机制
- 输出责任机制
- 状态模式
- 实现契约
- 任务到表达 / 责任的通用映射方法
- builder / scaffold / checklist 机制

### 当前例子
- `framework/expression/*`
- `framework/output/*`
- `framework/core/*`
- `BUSINESS-BUILDER-LAYER-BLUEPRINT.md`
- `CONVERSATIONAL-DEVELOPMENT-FRAMEWORK.md`

---

## 三、升级为 Framework 的判断标准

满足以下至少 2 条，才建议从 scenario 升格到 framework：

### 1. 不只一个场景需要
如果只有 FitSync 需要，默认先留在 FitSync。

### 2. 与业务语义弱相关
越接近“机制”，越适合 framework。
越接近“健康/学习/财务具体规则”，越应留在 scenario。

### 3. 已经重复出现
如果同样的问题、同样的模式在多个任务里反复出现，说明值得抽象。

### 4. 可以形成稳定接口 / 协议
如果抽出来后仍然是一堆临时例外和特判，说明还不适合进 framework。

### 5. 抽出来能明显降低后续重复建设
framework 的意义是降低未来成本，不是增加当前复杂度。

---

## 四、不应急着抽到 Framework 的信号

以下情况出现时，通常说明还不该抽：
- 还只有一个场景验证
- 仍然在快速变化
- 仍然 heavily tied to one domain
- 还没有稳定输入 / 输出边界
- 抽出来只是“看起来更高级”，但并不能复用

---

## 五、升级流程建议

推荐流程：

```text
Scenario need appears
→ implement in scenario first
→ observe repeated use / repeated pain
→ check placement criteria
→ if qualified, extract to framework
→ keep scenario as first adopter
```

也就是说：
- 先在场景里活下来
- 再决定是否值得升格

---

## 六、Builder Layer 中的使用方式

Builder 在帮助用户创建新业务时，应遵守：

### 1. 默认把新规则放 scenario
除非已经有明确证据证明它是 framework 级共性。

### 2. 如果用户问“这是不是该进 framework？”
先用判断标准检查，而不是直接回答“是”。

### 3. 如果边界不清楚
先留在 scenario，并在文档中标记：
- framework candidate
- observe before extraction

---

## 七、推荐标签

为了减少争议，可给内容先打标签：
- `scenario-only`
- `framework-candidate`
- `framework-core`
- `observe-before-extraction`

这比直接搬迁更稳。

---

## 八、FitSync 当前示例

### 已适合 framework
- expression layer
- output responsibility layer
- style profiles / switching
- implementation contract/template

### 暂时留 scenario 更合理
- health record model
- health summaries
- health hooks/scripts
- health-specific safety boundaries
- FitSync product interaction details

### 先观察再说
- localization
- language detection
- some tools spec pieces

---

## 九、一句话总结

Placement Rules 的核心不是“尽快抽象”，而是：

**先让场景长出来，再把真正稳定的共性能力抽成 framework。**
