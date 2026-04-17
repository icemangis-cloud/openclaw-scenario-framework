# Cultural Interpretation Spec v1

目标：在 Interpretation Layer 中加入文化感知能力，不只处理地理、时区、日历和语言，还要理解：
- 节日语境
- 传统菜 / 仪式性饮食
- 社交聚餐
- 宗教饮食限制
- 特殊时期的进食节律

核心思想：

**AI 不只是识别食物名，而要理解它在当前文化语境里的角色。**

---

## 一、为什么需要文化解释层

同样的饮食输入，在不同文化里意义不同。

例如：
- 月饼 / 粽子 / 年夜饭
- 感恩节火鸡 / 圣诞大餐
- 开斋节大餐 / 斋月进食节律
- 婚宴 / 家庭聚会 / 节庆聚餐

这些都不是普通日常饮食记录。
如果系统只按“热量项目”理解，会：
- 误判习惯与事件
- 错失社交/节庆语境
- 输出不近人情的判断

---

## 二、文化解释层处理对象

### 1. Festival food
节日食物 / 仪式性食物

### 2. Family / social meal context
家庭聚餐 / 社交聚餐 / 婚宴 / 庆祝餐

### 3. Religious practice context
宗教相关饮食限制 / 节律 / 节庆

### 4. Seasonal / regional traditional food
季节性、地域性传统饮食

### 5. Event vs habit distinction
区分：
- 一次特殊事件
- 长期习惯模式

---

## 三、解释目标

系统应尽量回答：
1. 这是不是文化或节庆语境下的输入？
2. 这是一次特殊事件，还是长期模式？
3. 它更该作为：
   - 普通 meal event
   - festival meal
   - social meal
   - religious-context meal
4. 输出时是否应更温和、更少规训、更重整体节奏而不是单餐判断？

---

## 四、推荐标签

建议在解释层先支持这些标签：
- `festival_context`
- `family_meal_context`
- `social_meal_context`
- `religious_context`
- `seasonal_food_context`
- `special_event_context`
- `habit_pattern`
- `one_off_event`

---

## 五、响应策略

### 默认原则
- 节庆/仪式性饮食默认不直接按日常规训标准处理
- 优先记录 + 理解语境
- 更关注“整体节奏”而不是“一次事件”

### 示例
用户说：
- 今天中秋吃了月饼

系统更好的反应应是：
- 先记下
- 理解这是节庆性摄入
- 不直接上升到日常饮食规训
- 如需反馈，强调整体节奏而不是单次摄入

---

## 六、与其他层的关系

### 与 Interpretation Layer
文化解释层是 Interpretation Layer 的扩展分支。

### 与 Canonical Mapping
文化语境理解后，可进一步沉淀：
- `rawLabel`
- `canonicalType`
- `canonicalSubtype`
- `contextTags`

### 与 Summary
summary 层应能识别：
- 本周高摄入是否主要来自节庆/社交事件
而不是直接误判成长期失控。

---

## 七、一句话总结

文化解释层的目标不是“记住更多菜名”，而是：

**理解食物和行为在当前文化语境里的意义。**
