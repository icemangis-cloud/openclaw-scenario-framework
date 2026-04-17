# Final Delivery Rules

目标：把 FitSync 最终用户可见输出收成稳定、短、可预期的交付层规则。

这份文件只处理：
- 用户最终看到什么样的回复
- 哪些内容必须被压住
- 哪些 deterministic 输出不该被二次扩写

---

## 1. Record confirm

适用：
- metrics logging
- meal logging
- workout logging

### 默认要求
- 最终输出只保留 1 句短确认
- 不解释
- 不教学
- 不补第二段
- 不给继续入口
- 不给菜单列表

### 如果脚本已给出短确认
- 不要再改写
- 不要再扩写
- 不要加第二句说明

---

## 2. Summary default

适用：
- 今天总结一下
- 这周总结一下

### 默认要求
- 尽量 1 段
- 尽量 1–2 句
- 1 个总体判断
- 最多 2–3 个关键事实
- 最多 1 个下一步重点

### 禁止
- 4+ bullets
- 长分析 memo
- category-by-category 展开
- 第二段分析补充

---

## 3. Duplicate resolution

适用：
- 同日重复指标
- 冲突值确认

### 默认要求
- 只保留 1 段
- 短
- 有限选项
- 协议稳定
- 不做长解释
- 不给建议
- 不补第二段说明

### 当前默认协议
- 显示层优先 `1 / 2 / 3`
- 兼容层允许 `A / B / C`

### 默认形态
- 1 句短说明
- 2–3 个选项
- 结束

---

## 4. Deterministic-first delivery

如果脚本 / hook / deterministic tool 已经产出合格短回复：
- 优先保留原意
- 不为“更像 AI”而加长
- 不为“更完整”而扩写

---

## 5. One-line principle

最终交付层优先：

**短、稳、够用。**
