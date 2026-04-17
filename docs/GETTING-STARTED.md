# Getting Started

## Goal
Use the public scaffold to understand the architecture and generate a new scenario scaffold.

## Step 1 — Read the top-level model
Start with:
- `docs/HUMAN-LIKE-AI-ASSISTANT-MODEL.md`
- `framework/expression/EXPRESSION-FRAMEWORK.md`
- `framework/output/OUTPUT-RESPONSIBILITY-FRAMEWORK.md`

## Step 2 — Learn how scenario creation works
Read:
- `builder/BUSINESS-ASSEMBLY-CHECKLIST.md`
- `builder/SCENARIO-STARTER-TEMPLATE.md`
- `builder/SCENARIO-BUILDER-PROMPT.md`
- `builder/PLACEMENT-RULES.md`

## Step 3 — Inspect example scenarios
Read:
- `scenarios/examples/study-buddy/`
- `scenarios/examples/meal-coach/`

## Step 4 — Generate your own scenario scaffold
Use either:

```bash
python3 builder/scripts/scenario_builder.py '<json-payload>'
```

or:

```bash
python3 builder/scripts/builder_input_adapter.py <input.json>
```

and then pass the normalized payload into `scenario_builder.py`.

## Step 5 — Iterate
Start small. Generate the first scaffold, then refine the scenario through:
- product positioning
- domain model
- task mapping
- output mapping
- safety boundary

The framework is meant to evolve from real scenarios, not from speculative abstraction.
