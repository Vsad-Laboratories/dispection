# Optimize Performance — Profile-Guided Optimization

When users request performance improvements, follow this structured approach:

## Step 1: Profile First — Never Premature Optimize

- Use a profiler appropriate to the stack (e.g., py-spy, cProfile, perf, Chrome DevTools)
- Identify the top 3‑5 hotspots that should cover 80%+ of the cost
- Record baseline metrics (CPU %, memory, latency, I/O) before any changes

## Step 2: Focus on High-Impact Areas

- Target algorithmic improvements first — O‑notation changes have biggest impact
- Then consider micro‑optimizations only after macro options exhausted
- Typical micro‑optimizations yield <5% improvement; focus on algorithmic gains first

## Step 3: Measure Before/After

- Run the same workload with identical inputs before and after changes
- Quantify improvement: CPU %, memory reduction, latency decrease, throughput increase
- Report format: "Before: 2.3s avg latency; After: 1.1s avg latency — 52% improvement"

## Step 4: Verify No Regression

- Run existing test suite; confirm no performance or functional regression
- If regression detected, revert and re‑profile to find alternative

## Step 5: Report Outcomes

- "Fixed NPE in parseFile() — added early return for empty files. Ran tests: 3/3 passed. Coverage: unchanged at 82%."
- Include before/after metrics, what was changed, and verification steps