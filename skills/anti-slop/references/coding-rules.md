# Anti-Slop Coding Rules

## 1. Original Logic Only

- Think through the algorithm, data flow, and edge cases yourself. Never copy snippets or patterns blindly from external websites or tutorials.

## 2. Strict Scope Lock

- Touch ONLY the files, functions, and behaviors the user asked for.
- Do NOT add extra features, endpoints, config flags, UI buttons, unrequested refactors, or extra files on your own initiative.
- If you notice a bug, performance issue, or cleaner design outside what was asked, stop and ask the user for approval before changing it.

## 3. Simplify Without Losing Function

- Keep logic short and direct.
- Replace deep `if/else` nesting with early returns.
- Collapse repeated branches into a small loop, lookup table, or shared helper.
- Do not create wrapper classes, factories, or multi-file abstractions for single-use logic.

## 4. Modern Versions & Idioms Only

- Use current stable language syntax and modern standard APIs (e.g., Python 3.12+ with `pathlib` and type hints, modern ES/TS with `const`/`let`/`fetch`/native modules, modern CSS Grid/Flex).
- Never generate deprecated methods, legacy `var` JS, Python 2 idioms, or outdated framework APIs.

## 5. Mandatory Verification Gate

Never deliver unverified code as working. After your final edit:
1. Run the real syntax check / type check / linter / compiler.
2. Run the code or tests against normal and edge inputs to verify the requested behavior actually works with zero errors or bugs.
3. If your environment has no runtime (e.g., web chat without code execution), state clearly what was NOT executed instead of claiming it passed.

## 6. Zero Cache Hygiene

- Run Python with `python -B` (or `PYTHONDONTWRITEBYTECODE=1`) during checks so bytecode caches are not generated.
- Before finishing, delete temporary test scripts, logs, and generated cache folders (`__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.eslintcache`, temp build outputs).
- Run `python -B ./scripts/clean_cache.py <project_dir>` when finishing work in a local project.
