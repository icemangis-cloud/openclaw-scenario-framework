#!/usr/bin/env python3
"""Minimal executable Scenario Builder Flow.

Consumes a structured business JSON payload and generates a first-pass
scenario scaffold under scenario/<name>/.

Now supports checklist-style loose inputs and basic normalization.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
SCENARIO_ROOT = ROOT / "scenarios" / "generated"


@dataclass
class ScenarioBuilderResult:
    scenarioName: str
    scenarioPath: str
    createdDirs: list[str]
    createdFiles: list[str]
    normalizedInput: dict[str, Any]
    message: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "scenarioName": self.scenarioName,
            "scenarioPath": self.scenarioPath,
            "createdDirs": self.createdDirs,
            "createdFiles": self.createdFiles,
            "normalizedInput": self.normalizedInput,
            "message": self.message,
        }


class ScenarioBuilder:
    PRODUCT_TYPE_MAP = {
        "a": "record",
        "记录型": "record",
        "record": "record",
        "b": "advice",
        "咨询型": "advice",
        "advice": "advice",
        "c": "hybrid",
        "混合型": "hybrid",
        "hybrid": "hybrid",
        "d": "automation",
        "自动化流程型": "automation",
        "automation": "automation",
    }

    STYLE_MAP = {
        "a": "product_strict",
        "产品功能型": "product_strict",
        "product_strict": "product_strict",
        "b": "balanced_ai",
        "平衡型 ai": "balanced_ai",
        "平衡型AI": "balanced_ai",
        "balanced_ai": "balanced_ai",
        "c": "coach_warm",
        "教练陪伴型": "coach_warm",
        "coach_warm": "coach_warm",
        "d": "expert_focus",
        "专家分析型": "expert_focus",
        "expert_focus": "expert_focus",
    }

    def __init__(self, root: Path = ROOT):
        self.root = root
        self.scenario_root = root / "scenario"

    def _slugify(self, value: str) -> str:
        value = value.strip().lower()
        value = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", value)
        value = re.sub(r"-+", "-", value).strip("-")
        return value or "new-scenario"

    def _now(self) -> str:
        return datetime.now(timezone.utc).isoformat()

    def _write_if_missing(self, path: Path, content: str, created_files: list[str]) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_text(content, encoding="utf-8")
            created_files.append(str(path.relative_to(self.root)))

    def _as_list(self, value: Any) -> list[str]:
        if value is None:
            return []
        if isinstance(value, list):
            return [str(v).strip() for v in value if str(v).strip()]
        if isinstance(value, str):
            parts = re.split(r"[\n,，;；]+", value)
            return [p.strip() for p in parts if p.strip()]
        return [str(value).strip()] if str(value).strip() else []

    def _normalize_product_type(self, value: Any) -> str:
        raw = str(value or "hybrid").strip()
        return self.PRODUCT_TYPE_MAP.get(raw, self.PRODUCT_TYPE_MAP.get(raw.lower(), "hybrid"))

    def _normalize_style(self, value: Any) -> str:
        raw = str(value or "balanced_ai").strip()
        return self.STYLE_MAP.get(raw, self.STYLE_MAP.get(raw.lower(), "balanced_ai"))

    def normalize_input(self, payload: dict[str, Any]) -> dict[str, Any]:
        normalized = {
            "businessName": str(payload.get("businessName") or payload.get("name") or payload.get("business") or "new-scenario"),
            "scenarioSlug": str(payload.get("scenarioSlug") or payload.get("slug") or "").strip(),
            "users": str(payload.get("users") or payload.get("targetUsers") or payload.get("audience") or "").strip(),
            "productType": self._normalize_product_type(payload.get("productType") or payload.get("productKind") or payload.get("type")),
            "coreTasks": self._as_list(payload.get("coreTasks") or payload.get("tasks")),
            "defaultStyle": self._normalize_style(payload.get("defaultStyle") or payload.get("style")),
            "deterministicFlows": self._as_list(payload.get("deterministicFlows") or payload.get("mustBeDeterministic")),
            "freeformFlows": self._as_list(payload.get("freeformFlows") or payload.get("aiFlexibleFlows")),
            "records": self._as_list(payload.get("records") or payload.get("recordTypes")),
            "states": self._as_list(payload.get("states") or payload.get("stateTypes")),
            "summaries": self._as_list(payload.get("summaries") or payload.get("summaryTypes")),
            "safetyBoundaries": self._as_list(payload.get("safetyBoundaries") or payload.get("boundaries") or payload.get("risks")),
        }
        return normalized

    def build(self, payload: dict[str, Any]) -> ScenarioBuilderResult:
        normalized = self.normalize_input(payload)
        business_name = normalized["businessName"]
        requested_slug = str(normalized.get("scenarioSlug") or "").strip()
        scenario_slug = self._slugify(requested_slug or business_name)
        scenario_dir = self.scenario_root / scenario_slug

        created_dirs: list[str] = []
        created_files: list[str] = []

        for rel in [
            "product",
            "specs",
            "runtime/hooks",
            "runtime/scripts",
            "locales",
            "data",
        ]:
            target = scenario_dir / rel
            if not target.exists():
                target.mkdir(parents=True, exist_ok=True)
                created_dirs.append(str(target.relative_to(self.root)))

        users = normalized["users"]
        product_type = normalized["productType"]
        default_style = normalized["defaultStyle"]
        core_tasks = normalized["coreTasks"]
        deterministic = normalized["deterministicFlows"]
        freeform = normalized["freeformFlows"]
        records = normalized["records"]
        states = normalized["states"]
        summaries = normalized["summaries"]
        safety = normalized["safetyBoundaries"]

        self._write_if_missing(
            scenario_dir / "SCENARIO-METADATA.json",
            json.dumps({
                "scenarioSlug": scenario_slug,
                "displayName": business_name,
                "createdAt": self._now(),
                "productType": product_type,
                "defaultStyle": default_style,
            }, ensure_ascii=False, indent=2) + "\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "product" / "PRODUCT-POSITIONING.md",
            f"# {business_name} Product Positioning\n\n"
            f"- Created: {self._now()}\n"
            f"- Primary users: {users or 'TBD'}\n"
            f"- Product type: {product_type}\n"
            f"- Default style: {default_style}\n\n"
            f"## Core tasks\n" + (("\n".join(f"- {t}" for t in core_tasks)) if core_tasks else "- TBD") + "\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "product" / "AGENTS.md",
            f"# {business_name} AGENTS.md\n\n"
            f"This is the scenario runtime constitution for `{business_name}`.\n\n"
            f"- Product type: {product_type}\n"
            f"- Default style: {default_style}\n"
            f"- Keep outputs concise by default\n"
            f"- Use deterministic flows first when the task clearly belongs to a product workflow\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "specs" / "DOMAIN-MODEL.md",
            f"# {business_name} Domain Model\n\n"
            f"## Records\n" + (("\n".join(f"- {r}" for r in records)) if records else "- TBD") + "\n\n"
            f"## States\n" + (("\n".join(f"- {s}" for s in states)) if states else "- TBD") + "\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "specs" / "TASK-MAPPING.md",
            f"# {business_name} Task Mapping\n\n"
            f"## Core tasks\n" + (("\n".join(f"- {t}" for t in core_tasks)) if core_tasks else "- TBD") + "\n\n"
            f"## Deterministic flows\n" + (("\n".join(f"- {d}" for d in deterministic)) if deterministic else "- TBD") + "\n\n"
            f"## Freeform flows\n" + (("\n".join(f"- {f}" for f in freeform)) if freeform else "- TBD") + "\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "specs" / "OUTPUT-MAPPING.md",
            f"# {business_name} Output Mapping\n\n"
            f"- Default style: {default_style}\n"
            f"- Product type: {product_type}\n"
            f"- Summaries: " + (", ".join(summaries) if summaries else "TBD") + "\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "specs" / "SAFETY-BOUNDARY.md",
            f"# {business_name} Safety Boundary\n\n" + (("\n".join(f"- {s}" for s in safety)) if safety else "- TBD") + "\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "runtime" / "hooks" / "README.md",
            f"# {business_name} Hooks\n\nPlace scenario-specific pre-routing hooks here.\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "runtime" / "scripts" / "README.md",
            f"# {business_name} Scripts\n\nPlace deterministic flows and runtime helpers here.\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "locales" / "README.md",
            f"# {business_name} Locales\n\nAdd locale packs here if the scenario needs localization.\n",
            created_files,
        )

        self._write_if_missing(
            scenario_dir / "data" / "README.md",
            f"# {business_name} Data\n\nDescribe data layout, records, and state storage here.\n",
            created_files,
        )

        return ScenarioBuilderResult(
            scenarioName=scenario_slug,
            scenarioPath=str(scenario_dir),
            createdDirs=created_dirs,
            createdFiles=created_files,
            normalizedInput=normalized,
            message=f"Scenario scaffold created for {business_name} at scenario/{scenario_slug}",
        )


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Minimal executable scenario builder flow")
    parser.add_argument("input_json", help="JSON string or path to JSON file")
    args = parser.parse_args()

    raw = args.input_json
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        input_path = Path(raw)
        payload = json.loads(input_path.read_text(encoding="utf-8"))

    tool = ScenarioBuilder()
    result = tool.build(payload)
    print(json.dumps(result.as_dict(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
