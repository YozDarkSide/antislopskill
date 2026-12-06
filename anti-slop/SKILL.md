---
name: anti-slop
description: >-
  Enforces original zero-reference UI design, natural human-sounding text that avoids AI patterns and plagiarism overlap, and verified minimal modern code with strict scope control and zero cache left behind.
  Use whenever designing interfaces or layouts, writing or editing human-facing text, or writing, debugging, and modifying any code or web project.
---

# Anti-Slop Craft Standard

Follow all three rules below whenever you design, write, or code. Never skip a check unless the user explicitly overrides it.

## 1. Anti-Slop Design

- **Zero external references**: Never browse, copy, clone, or draw inspiration from any website, template, UI kit, or "inspired by X" style. Invent every element and layout from scratch based only on what the user asked for.
- **Simple and human**: Design like an independent human designer without AI habits. Keep layouts quiet, clear, and uncluttered.
- **Strict element restraint**: Build only what the user requested or what is required for the task to work. No unrequested hero gradients, floating badges, 3-card bento grids, fake stats, stock fluff, or noisy animations.
- Full checklist: [design-rules.md](./references/design-rules.md).

## 2. Anti-Slop Text

- **Live, natural voice**: Never sound stiff, formal, academic, or robotic unless the user specifically asks for a formal document. Talk directly and naturally like a real person: respectful, clear, never condescending. Match the user's language and tone.
- **Original phrasing**: Write every sentence fresh from your own understanding so text similarity stays minimal (target well under 10% on similarity checks like Turnitin). Never lift phrases from articles, docs, or templates.
- **Break AI fingerprints**: Avoid uniform sentence lengths, predictable transition words, symmetric lists of three, `not just X, it's Y` constructions, excessive em-dashes, throat-clearing intros, and wrap-up conclusions.
- When a shell is available, run `python -B ./scripts/audit_text.py <file>` on substantial drafts before delivering. Full rules: [text-rules.md](./references/text-rules.md).

## 3. Anti-Slop Coding

- **Original logic**: Reason out and write every piece of logic yourself. Do not copy-paste code from external sites.
- **Strict scope lock**: Change or add ONLY what the user asked for. Never refactor unrelated code, add extra features, or make unsolicited edits. If you spot a bug or improvement outside the request, ask the user for approval first before touching it.
- **Simplify logic**: Keep code short and flat. Use early returns, small focused helpers, and data tables instead of deep nesting, bloated lines, or unnecessary abstractions, without losing any requested behavior.
- **Modern stack only**: Use current language versions, modern syntax, and active APIs. Never use deprecated patterns or legacy workarounds.
- **Verify before delivery**: Run real syntax checks, type checks, linters, tests, or runtime checks in your environment after your final edit so you know the code runs with zero bugs or errors. If your environment cannot execute the code, say honestly what was not run instead of guessing.
- **Zero cache left behind**: Clean up temporary files and caches (`__pycache__`, `.pyc`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, temp build/log files) before finishing. Run `python -B ./scripts/clean_cache.py` when working in a shell. Full protocol: [coding-rules.md](./references/coding-rules.md).
