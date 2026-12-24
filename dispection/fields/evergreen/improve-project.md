# Improve My Project — Structured Approach

When users request project improvements, present three options:

## Quick Wins (15-30 minutes)
- Dependency updates (latest safe versions)
- Lint/format fixes
- README improvements (installation, contribution guidelines)
- Comment or docstring additions for unclear sections
- CI pipeline small enhancements

## Medium Improvements (1-4 hours)
- Add missing test coverage for bug-prone areas
- Replace hardcoded values with config/environment variables
- Optimize a identified hotspot after profiling
- Refactor a medium-complexity function or module
- Add health check or status endpoint

## Major Refactor (half day+)
- Architecture redesign or migration to new framework
- Significant performance overhaul
- Multi-region or multi‑cloud support
- Major API redesign with breaking changes
- Request explicit user confirmation before proceeding

## Decision Framework

1. **Ask the user** which tier matches their risk tolerance and timeline
2. **Start with Quick Wins** — deliver immediate value, build trust
3. **Profile before optimizing** — never premature optimization
4. **Test after every change** — run existing tests; confirm no regression
5. **Report exactly what changed** — files modified, commands run, outcomes (not intentions)
6. **Match user's stated need** — "Make faster" ≠ "maximally optimize"; respect user intent
7. **Never rewrite entire project** — without explicit request; start small, iterate