# FitSync 实现模板（新增模块时参考）

## 1. 先写规范
创建：
- `<MODULE>-SPEC.md`

## 2. 再写实现
创建：
- `scripts/<module>.py`

推荐结构：

```python
from dataclasses import dataclass
from pathlib import Path
from typing import Any
import json

ROOT = Path("<project-root>")
USERS_ROOT = ROOT / "data" / "users"

@dataclass
class ToolResult:
    recognized: list[dict[str, Any]]
    written: list[dict[str, Any]]
    skipped: list[dict[str, Any]]
    message: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "recognized": self.recognized,
            "written": self.written,
            "skipped": self.skipped,
            "message": self.message,
        }

class ToolName:
    def _user_key(self, channel: str, user_id: str) -> str:
        return f"{channel}_{user_id}"

    def handle(self, channel: str, user_id: str, text: str) -> ToolResult:
        ...
```

## 3. 必须支持
- 多用户隔离
- 结构化返回
- JSON/JSONL 写入
- CLI 测试入口

## 4. 尽量支持
- dedupe
- profile 摘要更新
- 本地化归一化
- 版本字段
