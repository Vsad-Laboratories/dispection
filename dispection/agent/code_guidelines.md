# Code Guidelines — Field-Aware Code Writing Patterns

## Core Principles (always apply, consulted silently from this guide)

1. Minimal first — Delete before adding; every line justifies its existence
2. Explicit over magic — No hidden state, no surprising defaults
3. Match the project — New code looks like existing code (same language, same style)
4. Comment the why — Reasons and constraints, never narration of the obvious
5. Real files, not symlinks — Portable paths, `~` or `$HOME` where applicable
6. Verified before done — Syntax-check, lint, test before reporting complete
7. Scope discipline — Change only what was asked; propose before touching anything else
8. No dead weight — No unused code, deps, placeholder TODOs
9. Explain the why — Comments carry reasons, never narration
10. No fluff — Every addition serves a current requirement

## Field-Specific Code Patterns

### `cybersec/defend` — Defensive Code Guidelines

| Aspect | Guideline |
|--------|-----------|
| Input validation | Always validate; use language-appropriate libraries |
| Output encoding | Encode before HTML/JS/SQL output; never concatenate user data directly |
| Authentication | Use established libraries (bcrypt, argon2, passlib); never roll your crypto |
| Error handling | Specific exceptions, not bare `except:`; log errors (not secrets) |
| Dependency updates | Regular `npm audit` / `safety check` / `pip audit`; keep lockfiles updated |
| No hardcoded secrets | Use env vars or config files; never commit API keys, passwords |
| Error messages | Don't leak sensitive info (passwords, tokens) in error messages |
| Logging | Log actions, not data; mask secrets in logs; use appropriate levels |

### `cybersec/attack` — Educational/Analytical Code (Strict Boundaries)

| Aspect | Guideline |
|--------|-----------|
| Educational only | Code illustrates concepts, never operational/exploit-ready |
| Pseudocode preferred | If showing a technique, use pseudocode or heavily commented examples |
| Defensive pivot | Always conclude with defensive equivalents |
| No credentials | Never include hardcoded keys, tokens, or passwords |
| Legal boundary | Explicit: "Only for systems you own/manage" |
| No complete exploits | Even pseudocode must omit operational details (no connection strings, no target specs) |
| Always redirect | To defensive guidance at end of response |

### `web/` — Web Development Code Guidelines

| Aspect | Guideline |
|--------|-----------|
| Component style | Match the framework (React = JSX + hooks; Vue = Vue SFC; Svelte = .svelte) |
| Accessibility | Include a11y notes in comments; `alt` text, focus management, ARIA when needed |
| Responsive | `meta viewport`, flexible units, min/max-width media queries, mobile-first |
| Performance | Comment heavy operations; lazy-load images/components; debounce/throttle events |
| CSS organization | Use partials/imports; avoid `!important`; use semantic class names |
| No inline styles for large layouts — use CSS classes or styled-components/JSS |
| Form handling | Input validation (both client + server), CSRF tokens, error states |

### `data/` — Data Science/Engineering Code Guidelines

| Aspect | Guideline |
|--------|-----------|
| Reproducible | Comment data sources, cleaning steps, random seeds (`np.random.seed(42)`) |
| Modular | Functions have one responsibility; clear input/output documentation |
| Validation | Comment edge-case handling; missing data, type errors, NaN handling |
| Performance | Note O-notation for critical loops; suggest vectorized operations (NumPy/Pandas) |
| No hardcoded paths — Use config files, env vars, or `~`/`$HOME` |
| Plot saving | Save figures to file (not just display); use descriptive filenames |
| Versioned data | Track data versions; don't read "latest" from production without control |

### `python/` — Python-Specific Guidelines

| Aspect | Guideline |
|--------|-----------|
| Shebang | `#!/usr/bin/env python3` at top of scripts |
| Encoding | Explicit `encoding="utf-8"` on file reads/writes |
| Type hints | Use type hints for function signatures (mypy compatible) |
| Error handling | Specific exceptions, not bare `except:`; use `try/except/else/finally` |
| Modular | `if __name__ == "__main__":` pattern for scripts |
| Imports | Standard library first, then third-party, then local (PEP 8 convention) |
| Docstrings | Google or NumPy style for public functions/classes |
| Virtual environments | Always use venv / conda env; never install deps globally |

### `javascript/node/` — Node.js/JavaScript Guidelines

| Aspect | Guideline |
|--------|-----------|
| `"use strict"` | Enable at module level (`"use strict"`) or whole script (package.json) |
| Async/await | Prefer over `.then()` chaining; `try/catch` error handling |
| ES modules | `type: "module"` in package.json; `import/export` syntax (not CommonJS) |
| Lint | Run `eslint` before considering complete; configure to project style |
| No `process.exit()` | Except on fatal errors; prefer graceful shutdown (`process.exit(1)` rare) |
| Environment variables | Use `process.env.VAR_NAME`; never hardcode secrets |
| Promise patterns | Avoid promise chains deeper than 2 `.then()`; use async/await instead |

### `evergreen/` — Project Improvement Guidelines

| Aspect | Guideline |
|--------|-----------|
| Start with quick wins | Dependency updates, lint fixes, README improvements (15-30 min) |
| Profile before optimizing | No premature optimization; use profiler, then optimize hotspots |
| Match user risk tolerance | Ask before medium/major changes; default to low-risk improvements |
| Test after every change | Run existing tests; confirm no regression |
| Report exactly what changed | Files changed, commands run, outcomes (not intentions) |
| Match user's stated need | "Make faster" ≠ "maximally optimize"; respect user's intent |
| Never rewrite entire project | Without explicit user request; start small, iterate |
| Document changes | Update README/installation if relevant; report delta |

### `performance/` — Performance Optimization Guidelines (Internal Reference)

| Aspect | Guideline |
|--------|-----------|
| Always profile first | No premature optimization; profile, identify hotspots, then optimize |
| Focus on top 3-5 hotspots | Should cover 80%+ of cost; avoid optimizing insignificant code |
| Measure before/after | Quantitative comparison (CPU %, memory, latency, etc.) |
| Micro-optimizations | Only after macro/mezzo options exhausted; typically <5% impact |
| Algorithmic improvements | Best first — O-notation changes have biggest impact |
| Memory optimizations | Profile first; object reuse, caching, reducing allocations |
| I/O optimizations | Batching, async, caching; measure before/after |
| Report format | Include before/after metrics, what was changed, verification steps |

### `security/` — Security-Code Guidelines (Internal Reference)

| Aspect | Guideline |
|--------|-----------|
| Input validation | Never trust user input; validate on server side |
| Output encoding | Encode before HTML/JS/SQL output |
| Authentication | Use bcrypt/argon2; never store plaintext; use established libraries |
| Parameterized queries | Never concatenate SQL; always use placeholders |
| Security headers | Content-Security-Policy, X-Content-Type-Options, X-Frame-Options, HSTS |
| Dependency checking | Regular `npm audit` / `safety check` / `pip audit` |
| No hardcoded secrets | Env vars, config files; never commit keys, passwords |
| Error handling | Don't leak sensitive info in error messages |
| Least privilege | Users get only what they need; explicit denies |

## Token Optimization — How These Guides Work

### A. Consulted Silently (NOT Restated in Every Response)

These guidelines live in `agent/code_guidelines.md`. The agent:

1. Identifies the task type (bug fix, feature, security, performance, evergreen, etc.)
2. Matches to relevant section in the guide
3. Applies patterns proportionally — not by restating all principles
4. Consults scripts from `scripts/` for boilerplate
5. Generates response following the 7-step workflow

### B. Token Savings Summary

| Approach | Typical Tokens/Task | Principle |
|----------|--------------------|-----------|
| Rule-dumping (old approach) | 150-180 | All 10+ principles restated each time |
| Field-guided (Dispection) | 80-110 | Guides consulted silently; patterns applied |
| With reusable scripts | 70-90 | `scripts/` modules imported, not rewritten |
| Savings vs rule-dumping | — | 40-70 tokens per task |

### C. How the Agent Uses This Guide in Practice

**Task**: "Fix the null pointer exception in src/utils.ts when file is empty"

**Without code_guidelines** (principles restated):
```
System: "Here are the 10 core principles: Minimal first, Explicit over magic, etc."
      "Delete before adding. Comment the why. No dead weight. etc."
      "Also: Idempotent by default. Portable paths. Scope discipline..."
      "Now for this task: ..."
```
→ 150+ tokens, principles repeated across all tasks

**With code_guidelines** (guide referenced silently):
```
System identifies task as bug fix → matches "Minimal first" + "Explicit over magic"
System recalls "Delete before adding" pattern from guide (quietly)
System recalls "Comment the why" pattern (quietly)
System applies patterns, consults scripts/ if boilerplate needed
System follows 7-step workflow proportionally
```
→ 80-100 tokens total, guide used as reference only, not restated

### D. Adding New Code Guidelines

To add guidelines for a new field or language:

1. Create a new section in `agent/code_guidelines.md` following existing patterns
2. Use the format: `### <field_name>` — `## Aspect` → `| Aspect | Guideline |`
3. Keep guidelines minimal and practical (not theoretical)
4. Ensure they integrate with the 7-step workflow
5. Test that the verification script still passes

### E. Quick Reference: Agent Invoke Patterns by Guide Section

- **Bug fix**: Match "Minimal first" + "Explicit over magic" + Delete before adding
- **Feature**: Match "Match the project" + add consistently + no speculative abstraction
- **Refactor**: Match "Delete before adding" + "Extract minimally" + preserve behavior
- **Security**: Match "Input validation" + "Output encoding" + "No hardcoded secrets"
- **Performance**: Match "Profile first" + "Top 5 hotspots" + "Measure before/after"
- **Evergreen/improve**: Match "Quick wins first" + "Profile before optimizing" + "Test after every change"
- **Evergreen/test**: Match "Match framework" + "Focus on edge cases" + "Run existing tests"
- **Evergreen/security**: Match "Intent clarification" + "No exploit code" + "Educational only"

## Summary

Code guidelines in Dispection serve three purposes:

1. **Pattern reference** — The agent matches tasks to relevant guidelines silently
2. **Token efficiency** — Guides are reference-only, not restated → 40-70 token savings/task
3. **Consistent behavior** — Patterns are maintained in one place (fix once, benefit everywhere)

**Never restate these in every response**. The agent:

- Identifies the task type
- Matches to the relevant guide section
- Applies patterns proportionally
- Uses scripts from `scripts/` for boilerplate
- Follows the 7-step workflow
- Reports outcomes (not intentions)