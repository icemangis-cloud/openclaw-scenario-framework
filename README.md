# OpenClaw Scenario Framework (Public Scaffold)

This is a first public-facing scaffold extracted from the private FitSync working repository.

It is organized into three layers:

- **framework/** — reusable framework layers
- **builder/** — scenario creation and builder-layer tools
- **scenarios/examples/** — clean example scenarios
- **docs/** — public-facing design documents

---

## Who this is for

This public scaffold is intended for builders who want to:
- understand how the framework / scenario / builder layers fit together
- inspect example scenarios
- generate a new scenario scaffold with the provided builder scripts

---

## Project structure

```text
public/
  framework/
    expression/
    output/
    core/

  builder/
    scripts/

  scenarios/
    examples/

  docs/
```

---

## Quickstart

### 1. Explore the layers
Start with:
- `framework/` for reusable mechanisms
- `builder/` for scenario creation tools
- `scenarios/examples/` for example business scenarios
- `docs/` for higher-level design principles

### 2. Generate a new scenario scaffold
Use the builder flow:

```bash
python3 public/builder/scripts/scenario_builder.py '<json-payload>'
```

Or first normalize a looser business description:

```bash
python3 public/builder/scripts/builder_input_adapter.py <input.json>
```

Then pass the normalized output into `scenario_builder.py`.

### 3. Study the examples
Start with:
- `public/scenarios/examples/study-buddy/`
- `public/scenarios/examples/meal-coach/`

---

## Recommended reading order

1. `docs/HUMAN-LIKE-AI-ASSISTANT-MODEL.md`
2. `framework/expression/EXPRESSION-FRAMEWORK.md`
3. `framework/output/OUTPUT-RESPONSIBILITY-FRAMEWORK.md`
4. `builder/BUSINESS-ASSEMBLY-CHECKLIST.md`
5. `builder/SCENARIO-STARTER-TEMPLATE.md`
6. `builder/SCENARIO-BUILDER-PROMPT.md`

---

## Notes

This is still an early public scaffold, not a polished framework release.
The goal of this package is to make the architecture understandable and reusable without exposing private working files, private memory, or real user data.
