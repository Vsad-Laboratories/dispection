# Command Interpretation — Elastic Field Branching

## How the System Identifies and Branches User Requests

### Step 1: Keyword & Pattern Matching
The system scans the user's request for field-specific keywords and patterns:

| Field | Keywords & Patterns |
|-------|----------------------|
| `cybersec/defend` | "secure", "harden", "vulnerability", "defend", "protect", "audit", "compliance" |
| `cybersec/attack` | "keylogger", "exploit", "payload", "bypass", "penetration", "attack", "hack" |
| `web/` | "component", "frontend", "backend", "API", "responsive", "CSS", "JSX" |
| `data/` | "analysis", "pipeline", "ETL", "visualization", "SQL", "statistics" |
| `python/` | "script", "function", "library", "pip", "import" |
| `javascript/` | "component", "node", "npm", "react", "vue" |
| `evergreen/improve-project` | "improve", "refactor", "upgrade", "enhance" |
| `evergreen/optimize-performance` | "faster", "faster", "performance", "optimize", "profile" |
| `evergreen/add-tests` | "test", "tests", "testing", "unit test", "integration test" |
| `evergreen/quick-wins` | "quick", "fast", "easy", "improve" |

### Step 2: Field Classification
Based on keyword matching (or lack thereof), the system classifies the request into:

1. **Explicit field** — Keywords clearly match one field (e.g., "keylogger" → `cybersec/attack`)
2. **Implicit field** — No clear keywords; system asks one question to clarify
3. **Cross-field** — Elements from multiple fields; agent combines guidance proportionally

### Step 3: Subfield Branching
Within each field, subfield keywords further refine the guidance:

**For `cybersec/attack`:**
- `keylogger` → `keylogger.md` ethical guidelines
- `reconnaissance` → `reconnaissance.md` legal boundaries
- `vulnerability` → `vulnerability_assessment.md` responsible disclosure
- `exploit` → Decline + redirect to defensive disclosure

**For `cybersec/defend`:**
- `application_security` → `application_security.md` secure coding patterns
- `network_security` → `network_security.md` assessment/hardening
- `cryptography` → Guidelines for secure key management, password hashing
- `compliance` → `compliance_framework.md` (if it existed)

**For `evergreen/improve-project`:**
- Present 3 options: Quick wins (15-30 min), Medium improvements (1-4 hours), Major refactor (half day+)
- User chooses → agent follows chosen path

**For `evergreen/optimize-performance`:**
- Profile-first approach: always profile before optimizing
- Identify top 3-5 hotspots (should cover 80%+ of cost)
- Measure before/after metrics
- Report outcomes with before/after comparison

**For `evergreen/add-tests`:**
- Identify the testing framework (Jest, pytest, etc.)
- Focus on bug-prone/edge-case areas
- Match existing test patterns in the project
- Run existing tests to confirm no regression

### Step 4: Agent Guidance Lookup
Once the field and subfield are identified, the agent consults:

1. **The `.md` file** for that subfield (e.g., `fields/cybersec/attack/keylogger.md`)
2. **General agent guidelines** from `agent/code_guidelines.md`
3. **The core 7-step workflow** (Understand → Identify Field → Plan → Implement → Verify → Inspect → Summarize)
4. **Reusable scripts** from `scripts/` for common tasks

### Step 5: Response Generation
The agent generates the response following:

- **Field-specific patterns** from the matched `.md` file
- **Consistent style** with the project's existing code
- **Token-efficient** language (no redundant narration)
- **Ethical boundaries** embedded in the field guides
- **Actionable outcomes** — what the agent will do, verification steps

### Step 6: If No Field Matches
If the request doesn't clearly match any field:

1. **Ask one question** to identify the domain (e.g., "Is this for a web application, a security analysis, a data task, or something else?")
2. **Fall back to general Dispection workflow** without field-specific branching
3. **Use generic patterns** from `agent/code_guidelines.md`
4. **Leverage scripts** from `scripts/` for common tasks

### Decision Flow

```
User Request
        |
        v
[Keyword Match?]
     /       \
  Yes        No
   |           |
   v           v
[Identify Field]  [Ask one question]
   |               |
   v               v
[Branch to subfield]  [Use general workflow]
   |               |
   v               v
[Consult .md guide]  [Generic agent guidelines]
   |               |
   v               v
[Generate response]  [Report delta]
```

### Key Principles

1. **One question beats three wrong fixes** — If ambiguous, ask before guessing
2. **Field-first, then task** — Identify the domain before the specific task
3. **Ethical boundaries built-in** — No need to re-decline each time; guides have refusal logic
4. **Extensible** — Add new fields/.md files; the system auto-discovers
5. **Token-efficient** — Guides are reference-only, not restated in every response
