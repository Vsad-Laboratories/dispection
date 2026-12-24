# Quick Wins — Fast, Low‑Risk Improvements (15‑30 min)

When users request quick improvements, focus on these low‑risk, high‑velocity items:

## Typical Quick Wins

- **Dependency updates** — Run `npm audit --fix` / `safety update` / `pip install --upgrade`; verify no breaking changes
- **Lint/format fixes** — Run project linter/formatter and apply auto‑fixes; commit the changes
- **README improvements** — Add installation steps, contribution guide, or badges (maintenance‑friendly)
- **Missing comments or docstrings** — Add brief explanations for non‑obvious sections; avoid narrating the obvious
- **Configuration hardening** — Enable `strict: true` in linter, add `missing: true` to JSON schemas, set appropriate environment defaults
- **Small security tweaks** — Add `.env` example (no real secrets), enable `Content-Security-Policy` header placeholder, add `Referrer-Policy` meta tag

## Quick‑Win Decision Flow

1. **Identify a candidate** — something the user can act on in a single sitting
2. **Verify it’s safe** — no breaking changes, no untouched dependencies
3. **Execute and test** — run the test suite; confirm nothing broke
4. **Report the delta** — "Ran `npm audit --fix`; 3 vulnerabilities auto‑resolved; tests: 15/15 passed."
5. **Suggest the next step** — medium improvement or major refactor if the user wants more

## Guiding Principle

> Start with quick wins — deliver immediate value, build trust, then move to medium/major improvements proportionally.

**Never rewrite entire project** — without explicit user request; start small, iterate.