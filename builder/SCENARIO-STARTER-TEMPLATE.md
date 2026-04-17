# Scenario Starter Template v1

目标：给新业务场景提供一个最小可用的起步骨架（starter scaffold），让开发者或 AI 不需要从空白目录开始发明结构。

这份模板服务于：
- Business Builder Layer
- Conversational Development Framework
- Scenario generation / vibe coding

---

## 一、设计原则

### 1. Start minimal
第一版场景脚手架只提供最小必要结构，不追求一开始大而全。

### 2. Separate product / specs / runtime
至少要把：
- 产品层
- 规则/语义层
- 运行实现层
分开。

### 3. Scaffold before detail
先给可继续填充的骨架，再通过对话或 AI 继续细化内容。

### 4. Scenario-first
starter 是为具体业务场景服务，不是为 framework 自己服务。

---

## 二、推荐目录骨架

```text
scenario/<name>/
  product/
    AGENTS.md
    PRODUCT-POSITIONING.md
  specs/
    DOMAIN-MODEL.md
    TASK-MAPPING.md
    OUTPUT-MAPPING.md
    SAFETY-BOUNDARY.md
  runtime/
    hooks/
    scripts/
  locales/
  data/
```

---

## 三、各部分职责

## 1. `product/`
### `AGENTS.md`
产品运行宪法：
- 对外是什么助手
- 默认输出原则
- 高优先级运行规则

### `PRODUCT-POSITIONING.md`
产品定位：
- 目标用户
- 核心价值
- 使用场景
- 不做什么

---

## 2. `specs/`
### `DOMAIN-MODEL.md`
定义：
- 业务对象
- 关键 records / states
- 业务语义边界

### `TASK-MAPPING.md`
定义：
- 核心任务列表
- 哪些 deterministic
- 哪些允许 freeform

### `OUTPUT-MAPPING.md`
定义：
- task -> response mode
- task -> style profile
- task -> output responsibility mapping

### `SAFETY-BOUNDARY.md`
定义：
- 禁区
- 风险边界
- 必须出现的安全提醒

---

## 3. `runtime/`
### `hooks/`
放场景前置接线逻辑。

### `scripts/`
放 deterministic flows / record tools / summary tools 等实现。

---

## 4. `locales/`
如果业务需要本地化，放：
- locale pack
- 默认文案
- 术语映射

---

## 5. `data/`
放：
- 示例数据结构
- 每用户目录说明
- records / states 存储约定

---

## 四、最小启动版

如果要做最小 starter，可以先只生成：

```text
scenario/<name>/
  product/
    AGENTS.md
  specs/
    DOMAIN-MODEL.md
    TASK-MAPPING.md
    SAFETY-BOUNDARY.md
  runtime/
    hooks/
    scripts/
```

这已经足够开始第一轮开发。

---

## 五、生成顺序建议

当 Builder Layer 生成新场景时，建议按这个顺序：

1. 创建目录骨架
2. 生成 `PRODUCT-POSITIONING.md`
3. 生成 `DOMAIN-MODEL.md`
4. 生成 `TASK-MAPPING.md`
5. 生成 `AGENTS.md`
6. 生成最小 `hooks/` 与 `scripts/` skeleton
7. 继续通过对话迭代细化

---

## 六、适合 AI 自动生成的部分

AI 很适合先生成：
- 目录骨架
- 空模板文件
- 第一版定位文档
- 第一版任务映射
- 第一版运行骨架说明

AI 不应一开始就擅自补太多：
- 复杂业务逻辑
- 过深安全规则
- 过细场景边界

这些应通过后续对话逐步收敛。

---

## 七、一句话总结

Scenario Starter Template 的作用是：

**把一个新业务从“空白想法”推进到“可继续开发的第一版场景骨架”。**
