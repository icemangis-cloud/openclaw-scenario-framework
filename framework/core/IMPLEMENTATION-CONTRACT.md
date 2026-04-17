# FitSync Implementation Contract v1

目标：从已经落地的 `metrics_add.py` 与 `meal_add.py` 中提炼出统一实现规范，后续同类模块（如 `workout.add`、`summary.day`、`profile.update`）都按同样方式实现，并允许后续升级规范而不推倒重来。

---

## 一、适用范围

这份规范适用于 FitSync 内部所有“工具型实现模块”，尤其是：
- `metrics.add`
- `meal.add`
- `workout.add`
- `image.record`
- `summary.*`
- `profile.*`
- `intake.*`

---

## 二、统一模块结构

每个实现模块尽量遵循相同结构：

1. **数据类 / 结果类**
2. **核心类**（如 `MetricsAdd` / `MealAdd`）
3. **基础路径与用户目录处理**
4. **输入识别 / 解析**
5. **记录写入**
6. **摘要同步更新**（若需要）
7. **CLI main() 方便本地测试**

---

## 三、统一文件放置规则

实现文件统一放在：

```text
<project-root>/scripts/
```

例如：
- `metrics_add.py`
- `meal_add.py`
- `workout_add.py`
- `localization_helpers.py`

---

## 四、统一多用户隔离规则

所有实现模块必须：
- 接收 `channel + user_id`
- 统一生成 `userKey = <channel>_<userId>`
- 只读写：
  - `data/users/<userKey>/...`
- 绝不跨用户读写

---

## 五、统一输入输出规范

## 输入
每个模块至少支持：
- `channel`
- `user_id`
- `text` 或 `payload`

## 输出
每个模块建议返回统一结果对象，至少包含：
- `recognized`
- `written`
- `skipped`
- `message`

如果模块需要，还可扩展：
- `profileUpdated`
- `stateUpdated`
- `warnings`

---

## 六、统一结果类建议

示例：
```python
@dataclass
class ToolResult:
    recognized: list[dict[str, Any]]
    written: list[dict[str, Any]]
    skipped: list[dict[str, Any]]
    message: str
    profileUpdated: bool = False

    def as_dict(self) -> dict[str, Any]:
        return {
            "recognized": self.recognized,
            "written": self.written,
            "skipped": self.skipped,
            "message": self.message,
            "profileUpdated": self.profileUpdated,
        }
```

原则：
- 所有实现尽量返回结构化结果
- 不直接把终端日志当接口输出

---

## 七、统一数据写入规范

### 1. 记录层（Record layer）
- 只追加事实记录
- 不写长分析
- 用 JSONL 存时间序列事件

### 2. 摘要层（Profile layer）
- 只更新少量当前摘要字段
- 不替代历史记录层

### 3. Workflow layer
- 单独管理流程状态，不和 profile 混写

---

## 八、统一去重规范

每个记录型实现都应有：
- `dedupeKey`
- `_read_existing_keys()`
- `_append_*()`

原则：
- 完全重复不再写
- 新增信息可写 `update`
- 去重规则由 spec 文件定义

---

## 九、统一本地化处理规范

凡涉及数值、单位、语言偏好：
- 输入前先 parse / normalize
- 内部统一存标准单位
- 输出前再 format
- 遵守：
  - `LOCALIZATION-SPEC.md`
  - `LANGUAGE-DETECTION-SPEC.md`
  - `localization_helpers.py`

---

## 十、统一 CLI 测试规范

每个实现模块都应带 `main()`，支持本地测试。

示例：
```bash
python3 scripts/metrics_add.py <userId> '今天体重 64.8'
python3 scripts/meal_add.py <userId> '今天午饭吃了鸡胸肉饭和青菜'
```

作用：
- 方便调试
- 方便做最小闭环验证
- 方便后续接 hook / orchestration

---

## 十一、统一分层职责

### 实现模块负责
- 识别
- 归一化
- 写入
- 更新摘要
- 返回短确认结果

### 不负责
- 长篇解释
- 最终用户产品话术设计
- 多专家冲突处理
- 长总结

这些交给：
- 总控
- Summary layer
- 协同层

---

## 十二、统一扩展方式

后续新增模块时，不要自由发挥新结构。

优先按这个顺序：
1. 先写 spec（例如 `WORKOUT-ADD-SPEC.md`）
2. 再按本 contract 写实现
3. 再接 automation / hooks
4. 再纳入 summary / orchestration

---

## 十三、版本化建议

为了支持未来修改规范，建议：

### 1. 文档版本化
例如：
- `METRICS-ADD-SPEC.md` 当前就是 v2
- `Implementation Contract v1`

### 2. 记录版本化
例如事件中带：
- `metricVersion`
- 未来也可加：`mealVersion` / `workoutVersion`

### 3. 模块内部保留兼容点
例如：
- 旧字段读取兼容
- 新字段优先写入

这样以后改规范，不需要全部推倒重写。

---

## 十四、建议的后续统一模板

以后新增模块优先照这个清单来：

- `<NAME>-SPEC.md` 定义规则
- `scripts/<name>.py` 实现最小骨架
- 支持多用户路径
- 支持 dedupe
- 支持 CLI 测试
- 有结构化 result
- 必要时更新 profile / workflow / records

---

## 十五、当前已符合本规范的模块

- `scripts/metrics_add.py`
- `scripts/meal_add.py`
- `scripts/localization_helpers.py`
- `scripts/intake_engine.py`（部分符合，偏 workflow 引擎）
