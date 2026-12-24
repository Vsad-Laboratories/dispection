# Application Security — Language-Specific Secure Coding Guidelines

## Core Principles (always apply, consulted silently from this guide)

1. **Input validation** — Always validate; use language-appropriate libraries
2. **Output encoding** — Encode before HTML/JS/SQL output; never concatenate user data directly
3. **Authentication** — Use established libraries (bcrypt, argon2, passlib); never roll your crypto
4. **Error handling** — Specific exceptions, not bare `except:`; log errors (not secrets)
5. **Dependency updates** — Regular `npm audit` / `safety check` / `pip audit`; keep lockfiles updated
6. **No hardcoded secrets** — Use env vars or config files; never commit API keys, passwords
7. **Error messages** — Don't leak sensitive info (passwords, tokens) in error messages
8. **Logging** — Log actions, not data; mask secrets in logs; use appropriate levels

## Language-Specific Patterns

### Python

- Shebang: `#!/usr/bin/env python3`
- Encoding: Explicit `encoding="utf-8"` on file reads/writes
- Type hints: Use type hints for function signatures (mypy compatible)
- Error handling: Specific exceptions, not bare `except:`; use `try/except/else/finally`
- Modular: `if __name__ == "__main__":` pattern for scripts
- Imports: Standard library first, then third-party, then local (PEP 8 convention)
- Docstrings: Google or NumPy style for public functions/classes
- Virtual environments: Always use venv / conda env; never install deps globally

### JavaScript / Node

- `"use strict"`: Enable at module level or whole script
- Async/await: Prefer over `.then()` chaining; `try/catch` error handling
- ES modules: `type: "module"` in package.json; `import/export` syntax
- Lint: Run `eslint` before considering complete; configure to project style
- No `process.exit()`: Except on fatal errors; prefer graceful shutdown
- Environment variables: Use `process.env.VAR_NAME`; never hardcode secrets
- Promise patterns: Avoid promise chains deeper than 2 `.then()`; use async/await

### General Secure Coding

- Use parameterized queries; never concatenate SQL
- Apply security headers: Content-Security-Policy, X-Content-Type-Options, X-Frame-Options, HSTS
- Dependency checking: Regular `npm audit` / `safety check` / `pip audit`
- Least privilege: Users get only what they need; explicit denies