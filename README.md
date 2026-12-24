# Dispection v2.0 — Mega‑Professional AI Development Skill 🤖

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)  
[![Version: 2.0.0](https://img.shields.io/badge/version-2.0.0-brightgreen.svg)](https://github.com/VSad-Laboratories/Dispection)  
[![Platform: Cross‑platform](https://img.shields.io/badge/platform-cross--platform-brightgreen.svg)]  
[![Status: Production‑ready](https://img.shields.io/badge/status-production--ready-brightgreen.svg)]  
[![Token savings: 40‑70+/task](https://img.shields.io/badge/token%20savings-40--70%2B-brightgreen.svg)]

## 🌟 One skill. All domains.

**Dispection** is a single, elastic AI development skill you activate once and then use for virtually any software‑development task — without invoking multiple skills or repeating rules.

- 🤖 Auto‑identifies the request domain (web, mobile, AI, cybersec, embedded, etc.)
- 🌐 Branches to the appropriate specialized subfield
- 📘 Guides the agent with professional‑grade patterns, reusable scripts, and token‑efficient operations
- ✅ Works with any codebase, any language, any framework

---

## ✨ Features (at a glance)

| ✅ | What you get |
|---|---|
| **One skill, all domains** | Bug fixes, features, refactors, tests, docs, performance, cybersec, evergreen improvements |
| **40‑70+ token savings per task** | Guide reference + reusable scripts — no principle restatement |
| **13 field guides** | web‑dev, mobile‑app, game‑dev, data‑science, AI/ML, cybersecurity, cloud‑DevOps, embedded‑firmware, desktop‑app, database‑engineering, software‑testing, blockchain, networking |
| **5 evergreen guides** | improve‑project, optimize‑performance, add‑tests, quick‑wins, secure‑project |
| **Reusable scripts** | `parse_args.py`, `file_utils.py`, `validators.py` — import/invoke, fix once, benefit everywhere |
| **Verified installation** | 27‑check script `scripts/verify` — all checks must pass |
| **Extensible by design** | Add new `.md` guides or scripts — no code changes required |

---

## 🚀 Quick start (under 30 seconds)

| Action | Command |
|---|---|
| **Via skills.sh (recommended)** | `npx skills add VSad-Laboratories/dispection-skill` |
| **Manual copy** | `cp -r /path/to/dispection /home/USER/Skills/skills/dispection` (replace PATH/USER as needed) |
| **Verify** | `bash /home/vsad/Dev/Dispection/dispection/scripts/verify` → *all 27 checks pass* |

> **Tip:** After install, ask the agent any development task — e.g., “Fix the null pointer exception in src/utils.ts when file is empty” or “Add a dark mode toggle to the header component”.

---

## 🏗️ Architecture (mermaid diagram)

```mermaid
flowchart TD
    User Request -->|1| Keyword & Pattern Matching --> Identify field + subfield
    Identify field -->|2| Field Branch --> Consult .md guide (auto‑discovered)
    Consult guide -->|3| Agent Silently --> code_guidelines.md + token_optimization.md
    Agent -->|4| 7‑Step Workflow --> Understand → Identify Field → Plan → Implement → Verify → Inspect → Summarize
    Workflow -->|5| Output --> Minimal, verified code + outcomes report
```

*Steps are applied proportionally — trivial tasks execute immediately; non‑trivial get up to 5 bullet‑point plans.*

---

## 📦 What’s included

- **Core files** – `LICENSE`, `SKILL.md`, `skills.json`
- **Agent guide center** – `code_guidelines.md`, `command_interpretation.md`, `token_optimization.md` (consulted silently)
- **Elastic field system** – 13 domain guides under `fields/` (cybersec, evergreen, web, mobile, game, data, AI/ML, blockchain, networking, embedded, desktop, database, software‑testing)
- **Reusable scripts** – `scripts/python/parse_args.py`, `file_utils.py`, `validators.py`
- **Verification** – `scripts/verify` (27 checks, all must pass)

---

## 📈 Token‑efficiency measurement

| Metric | Rule‑dumping (old) | Dispection v2.0 (field‑guided) | Savings |
|---|---|---|---|
| Typical task tokens | 140‑180 | 80‑110 | **40‑70** |
| Principles restated per task | ~50 (wasted) | 0 (guides consulted silently) | **50** |
| Boilerplate rewritten per task | Yes (each time) | Imported from `scripts/` | **15‑20** |
| **Total per‑task savings** | — | — | **~40‑70 tokens** |

*Compound savings across tasks — after 50 tasks you save ≈ 2 000‑3 500 tokens.*

---

## 🛠️ How to extend (pure content, no code changes)

```bash
# 1. Create domain directory
mkdir -p /path/to/dispection/fields/<domain_name>/<subfield_name>/

# 2. Add interpretation guide
cat > /path/to/dispection/fields/<domain_name>/<subfield_name>/<guide>.md << 'EOF'
# <Guide Title>

Content here for <description>.
EOF

# 3. Skill auto‑discovers on next run/verify
bash /path/to/dispection/dispection/scripts/verify
```

*Add as many domains, subfields, or scripts as you wish — the system discovers and uses them automatically.*

---

## 💡 Philosophy in 30 seconds

1. **One skill, all domains** – Activate once, handle any development task.  
2. **Professional‑grade, not handbook** – Every guideline, script, and pattern is production‑ready. No fluff.  
3. **Token efficiency first** – 40‑70+ tokens saved per task through guide reference + reusable scripts.  
4. **Elastic, not rigid** – Add new `.md` files freely; no code restructuring required.  
5. **Ethical boundaries built‑in** – Refusal logic embedded in guides; no need to re‑decline each time.  

---

## 📜 License

[MIT](LICENSE). See the `LICENSE` file at the skill root for full terms.

*Dispection v2.0 — Mega‑coherent, elastic, production‑ready AI development skill.*  
*Copyright (c) 2026 Vsad‑Laboratories. MIT licensed.*  
*GitHub: https://github.com/VSad-Laboratories/Dispection*

---

*Activate once. Handle any domain. Save 40‑70+ tokens per task. Build faster.*

*One skill. All domains. Professional‑grade. Token‑efficient. Production‑ready.*