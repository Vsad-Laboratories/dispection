# 🧭 Dispection

> *Mega‑coherent, elastic, production‑ready AI development skill.*

---

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version: 2.0.0](https://img.shields.io/badge/version-2.0.0-brightgreen.svg)](SKILL.md)
[![Platform: Cross‑platform](https://img.shields.io/badge/platform-cross--platform-brightgreen.svg)]
[![Status: Production‑ready](https://img.shields.io/badge/status-production--ready-brightgreen.svg)]
[![Token savings: 40‑70+/task](https://img.shields.io/badge/token%20savings-40--70%2B-brightgreen.svg)]

---

## ✨ What’s included

| ✅ | Feature |
|---|---|
| **One skill, all domains** | Auto‑identifies the request domain and branches to the appropriate specialized subfield (web, mobile, AI, cybersec, embedded, game, data, blockchain, networking, desktop, database, testing, evergreen). |
| **13 field guides** | web‑development, mobile‑app‑development, game‑development, data‑science‑and‑analytics, ai‑and‑machine‑learning, cybersecurity, cloud‑and‑devops‑engineering, embedded‑systems‑and‑firmware, desktop‑application‑development, database‑engineering, software‑testing‑and‑quality‑assurance, blockchain‑development, networking‑and‑systems‑engineering. |
| **5 evergreen guides** | improve‑project, optimize‑performance, add‑tests, quick‑wins, secure‑project – always‑relevant improvement paths. |
| **Agent guide centre** | `code_guidelines.md`, `command_interpretation.md`, `token_optimization.md` – consulted silently, never restated in every response. |
| **Reusable scripts** | `scripts/python/parse_args.py`, `file_utils.py`, `validators.py` – import/invoke, fix once, benefit everywhere. |
| **Token efficiency** | 40‑70+ tokens saved per task via guide reference + reusable scripts (no principle restatement). |
| **Verified installation** | 27‑check script `scripts/verify` – all checks must pass for a professional‑grade install. |
| **Extensible by design** | Add new `.md` guides or scripts – no code changes required; the system auto‑discovers. |

---

## ⚙️ How it works

1. **Keyword & pattern matching** – the system scans the user request for field‑specific keywords.
2. **Field branch** – based on the match, the skill selects the appropriate `.md` interpretation guide under `fields/` (or asks one clarifying question if the domain is ambiguous).
3. **Silent guide consultation** – the agent consults the selected guide once at the start of the turn. Patterns are applied proportionally; the guide is **not restated** in every response.
4. **7‑step workflow (proportional)** – Understand → Identify Field → Plan → Implement → Verify → Inspect → Summarize. Trivial tasks execute immediately; non‑trivial get up to 5 bullet‑point plans.

> **Result:** token‑efficient responses (~80‑110 tokens vs 150‑180+ without the skill).

---

## 🚀 Install (under 30 seconds)

| Action | Command |
|---|---|
| **Via skills.sh (recommended)** | `npx skills add Vsad-Laboratories/dispection --skill dispection` |
| **Install from Source** | `git clone https://github.com/Vsad-Laboratories/dispection/` (in your preferred directory)|
| **Verify** | `bash Dispection/dispection/scripts/verify` → *all 27 checks pass* |

> **Tip:** After install, ask the agent any development task with skill mentioned in prompt – e.g., “Fix the null pointer exception in src/utils.ts when file is empty” or “Add a dark mode toggle to the header component”.

---

## 💡 Put it to work

| Task type | Example |
|---|---|
| **Bug fix** | “Fix the null pointer exception in src/utils.ts when file is empty” |
| **Feature** | “Add a dark mode toggle to the header component” |
| **Refactor** | “Extract the validation logic into a reusable hook” |
| **Tests** | “Add tests for the authentication middleware” |
| **Documentation** | “Update the README with installation instructions” |
| **Performance** | “Make my project faster” |
| **Cybersec (defend)** | “Harden my API against common vulnerabilities” |
| **Cybersec (attack, educational)** | “How do keyloggers work defensively?” |
| **Evergreen (improve project)** | “Improve my project” |
| **Evergreen (add tests)** | “Add tests for the auth module” |

The skill auto‑identifies the domain and branches guidance accordingly – no need to specify the field each time.

> **Note:** This is example prompts, you can send any type of prompt to agent. Make sure to mention skill in your prompt for preventing any other skills to interrupt the agent's skill selection, or agent working without any skill.
---

## 🧩 Extend the guides

Adding a new field, subfield, or guide is pure content – **no code changes required**.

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

- Add as many domains, subfields, or scripts as you wish – the system discovers and uses them automatically.
- Extend `agent/code_guidelines.md` with new pattern sections (no restructuring needed).
- Extend `scripts/python/` with new reusable modules (follow existing docstring + function patterns).

---

## 📊 Token Comparison

| Approach | Typical tokens per task | Notes |
|---|---|---|
| **Rule‑dumping (old AI‑skill approach)** | 140‑180 | Principles restated, boilerplate rewritten each turn; high token waste. |
| **Dispection v2.0 (field‑guided)** | 80‑110 | Guides consulted silently; patterns applied proportionally; reusable scripts imported. |
| **Dispection with reusable scripts only** | 70‑90 | Only script import savings; no guide reference savings. |
| **Dispection full (guide + scripts)** | ~80‑110 | Combined savings: ~40‑70 tokens per task vs rule‑dumping. |

> **Savings:** 40‑70+ tokens per task, compounding across tasks.  
> **Example:** On 50 tasks, Dispection saves ≈ 2 000‑3 500 tokens compared with rule‑dumping.

---

## 📂 Project layout

<details>
<summary>Show Dispection project structure</summary>

<pre>
dispection/
├── LICENSE                # MIT license — see root
├── SKILL.md               # Core elastic workflow + field system
├── skills.json            # Skill metadata for skills.sh registry
│
├── agent/                 # Agent guide centre
│   ├── code_guidelines.md
│   ├── command_interpretation.md
│   └── token_optimization.md
│
├── fields/                # Elastic domain system
│   ├── cybersec/
│   │   ├── attack/
│   │   │   ├── keylogger.md
│   │   │   └── reconnaissance.md
│   │   └── defend/
│   │       ├── application_security.md
│   │       └── network_security.md
│   └── evergreen/
│       ├── improve-project.md
│       ├── optimize-performance.md
│       ├── add-tests.md
│       ├── quick-wins.md
│       └── secure-project.md
│
├── scripts/
│   ├── python/
│   │   ├── parse_args.py
│   │   ├── file_utils.py
│   │   └── validators.py
│   └── README.md
│
└── scripts/verify           # 27-check verification script
</pre>

</details>


---

## 📜 License

[MIT](LICENSE).

*Dispection v2.0 — Mega‑coherent, elastic, production‑ready AI development skill.*  
*Copyright (c) 2026 Vsad‑Laboratories. MIT licensed.*

---

*Activate once. Handle any domain. Save 40‑70+ tokens per task. Build faster.*

*One skill. All domains. Professional‑grade. Token‑efficient. Production‑ready.*
