#!/usr/bin/env python3
"""Minimal builder input adapter.

Turns looser conversational/business summaries into a normalized payload
that `scenario_builder.py` can consume.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]


@dataclass
class BuilderInputAdapterResult:
    normalizedInput: dict[str, Any]
    missingFields: list[str]
    assumptions: list[str]
    message: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "normalizedInput": self.normalizedInput,
            "missingFields": self.missingFields,
            "assumptions": self.assumptions,
            "message": self.message,
        }


class BuilderInputAdapter:
    PRODUCT_TYPE_MAP = {
        "记录": "record",
        "记录型": "record",
        "record": "record",
        "咨询": "advice",
        "咨询型": "advice",
        "advice": "advice",
        "混合": "hybrid",
        "混合型": "hybrid",
        "hybrid": "hybrid",
        "自动化": "automation",
        "自动化流程": "automation",
        "automation": "automation",
    }

    STYLE_MAP = {
        "产品": "product_strict",
        "产品功能型": "product_strict",
        "product": "product_strict",
        "平衡": "balanced_ai",
        "平衡型ai": "balanced_ai",
        "平衡型AI": "balanced_ai",
        "balanced": "balanced_ai",
        "教练": "coach_warm",
        "教练陪伴型": "coach_warm",
        "coach": "coach_warm",
        "专家": "expert_focus",
        "专家分析型": "expert_focus",
        "expert": "expert_focus",
    }

    def _as_list(self, value: Any) -> list[str]:
        if value is None:
            return []
        if isinstance(value, list):
            return [str(v).strip() for v in value if str(v).strip()]
        if isinstance(value, str):
            parts = re.split(r"[\n,，;；]+", value)
            return [p.strip() for p in parts if p.strip()]
        return [str(value).strip()] if str(value).strip() else []

    def _normalize_product_type(self, value: Any) -> str | None:
        if value is None:
            return None
        raw = str(value).strip()
        return self.PRODUCT_TYPE_MAP.get(raw, self.PRODUCT_TYPE_MAP.get(raw.lower()))

    def _normalize_style(self, value: Any) -> str | None:
        if value is None:
            return None
        raw = str(value).strip()
        return self.STYLE_MAP.get(raw, self.STYLE_MAP.get(raw.lower()))

    def adapt(self, payload: dict[str, Any]) -> BuilderInputAdapterResult:
        assumptions: list[str] = []

        business_name = payload.get("businessName") or payload.get("name") or payload.get("idea") or payload.get("business")
        scenario_slug = payload.get("scenarioSlug") or payload.get("slug")
        users = payload.get("users") or payload.get("targetUsers") or payload.get("audience")
        product_type = self._normalize_product_type(payload.get("productType") or payload.get("productKind") or payload.get("type"))
        default_style = self._normalize_style(payload.get("defaultStyle") or payload.get("style"))

        core_tasks = self._as_list(payload.get("coreTasks") or payload.get("tasks") or payload.get("coreFunctions"))
        deterministic = self._as_list(payload.get("deterministicFlows") or payload.get("mustBeDeterministic"))
        freeform = self._as_list(payload.get("freeformFlows") or payload.get("aiFlexibleFlows"))
        records = self._as_list(payload.get("records") or payload.get("recordTypes"))
        states = self._as_list(payload.get("states") or payload.get("stateTypes"))
        summaries = self._as_list(payload.get("summaries") or payload.get("summaryTypes"))
        safety = self._as_list(payload.get("safetyBoundaries") or payload.get("boundaries") or payload.get("risks"))

        if not product_type:
            if records and core_tasks:
                product_type = "hybrid"
                assumptions.append("productType inferred as hybrid because both records and task flows were provided")
            elif records:
                product_type = "record"
                assumptions.append("productType inferred as record because record types were provided")
            else:
                product_type = "hybrid"
                assumptions.append("productType defaulted to hybrid")

        if not default_style:
            default_style = "balanced_ai"
            assumptions.append("defaultStyle defaulted to balanced_ai")

        normalized = {
            "businessName": str(business_name or "new-scenario"),
            "scenarioSlug": str(scenario_slug or "").strip(),
            "users": str(users or "").strip(),
            "productType": product_type,
            "coreTasks": core_tasks,
            "defaultStyle": default_style,
            "deterministicFlows": deterministic,
            "freeformFlows": freeform,
            "records": records,
            "states": states,
            "summaries": summaries,
            "safetyBoundaries": safety,
        }

        missing_fields = [
            key for key, value in normalized.items()
            if key in {"businessName", "users", "coreTasks"} and (not value or value == "new-scenario")
        ]

        return BuilderInputAdapterResult(
            normalizedInput=normalized,
            missingFields=missing_fields,
            assumptions=assumptions,
            message="Builder input adapted into normalized scenario payload.",
        )


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Minimal builder input adapter")
    parser.add_argument("input_json", help="JSON string or path to JSON file")
    args = parser.parse_args()

    raw = args.input_json
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        payload = json.loads(Path(raw).read_text(encoding="utf-8"))

    tool = BuilderInputAdapter()
    result = tool.adapt(payload)
    print(json.dumps(result.as_dict(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
