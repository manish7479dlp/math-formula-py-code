# Math Formula Agent

A multi-agent AI system built with [Google ADK](https://google.github.io/adk-docs/) that converts LaTeX mathematical formulas into executable Python code and computes real numerical results.

## Overview

The agent accepts a LaTeX formula from the user, identifies the required input variables, generates accurate Python code to evaluate the formula, and executes it — returning the real computed output.

### Agent Architecture

```
root_agent
└── formula_agent          ← Converts LaTeX → Python code
    └── code_executor_agent  ← Executes generated code via tool
```

| Agent | Model | Role |
|---|---|---|
| `root_agent` | Gemini 2.5 Flash | Entry point, delegates to `formula_agent` |
| `formula_agent` | Gemini 2.5 Flash | Parses LaTeX, collects inputs, generates Python code |
| `code_executor_agent` | Gemini 2.5 Flash | Executes code and reports results |

## Workflow

1. **User provides a LaTeX formula** (e.g. `E = \frac{1}{2}mv^2`)
2. **Phase 1 — Analysis:** `formula_agent` identifies all required variables and prompts the user for their values.
3. **Phase 2 — Execution:** Once values are supplied, the agent generates Python code (using `math`, `numpy`, or `sympy` as appropriate) and delegates execution to `code_executor_agent`, which runs the code and returns the real output.

## Project Structure

```
math-formula-py-code/
└── my_agent/
    ├── __init__.py      # Package entry point
    ├── agent.py         # Agent definitions and wiring
    ├── instruction.py   # System prompts for each agent
    └── tools.py         # execute_python_code tool (sandboxed exec)
```

## Setup

### Prerequisites

- Python 3.10+
- A Google AI API key with access to Gemini 2.5 Flash

### Installation

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd math-formula-py-code
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install google-adk
   ```

4. Configure your API key in `my_agent/.env`:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

### Running the Agent

```bash
adk run my_agent
```

Or launch the ADK web UI:

```bash
adk web
```

## Example

**User:** `E = \frac{1}{2}mv^2`

**Agent (Phase 1):**
> This formula computes the **kinetic energy** of an object.
>
> Please provide:
> 1. `m` — mass of the object (kg)
> 2. `v` — velocity of the object (m/s)

**User:** `m = 10, v = 5`

**Agent (Phase 2):** Generates and executes:
```python
import math

def kinetic_energy(m: float, v: float) -> float:
    """Computes kinetic energy: E = 0.5 * m * v^2"""
    return 0.5 * m * v ** 2

result = kinetic_energy(m=10, v=5)
print(f"Kinetic Energy: {result} J")
```

**Execution Result:**
```
Kinetic Energy: 125.0 J
```

## Notes

- Code is executed in an isolated namespace using Python's `exec()`. External network access and file system writes are not explicitly sandboxed — avoid running in untrusted environments without additional safeguards.
- The agent selects `math`, `numpy`, or `sympy` based on the nature of the formula.
