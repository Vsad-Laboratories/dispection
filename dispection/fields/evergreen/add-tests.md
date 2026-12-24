# Add Tests — Framework Matching

When users request test addition, follow this structured approach:

## Step 1: Identify the Testing Framework

- Determine the project's existing test framework (Jest, pytest, JUnit, TestNG, etc.)
- Match the new tests to the same framework and conventions
- If no framework exists, suggest adding one appropriate to the language

## Step 2: Focus on Bug‑Prone and Edge‑Case Areas

- Review recent bug reports or crash logs for test ideas
- Add tests for recently fixed bugs (regression tests)
- Cover edge cases: empty inputs, null values, max/min boundaries, race conditions
- Target critical paths: authentication, data validation, financial calculations

## Step 3: Match Existing Test Patterns

- Use the same style, naming conventions, and assertion patterns as the project
- Follow the project's fixture setup and test data conventions
- Keep test names descriptive: `should_return_failure_for_invalid_email` rather than `test1`

## Step 4: Run Existing Tests First

- Confirm the current test suite passes before adding new tests
- Add new tests in a separate file or section to keep isolation
- After adding, run the full suite to confirm no regression

## Step 5: Report Outcomes

- "Added 7 pytest tests for validation edge cases. Ran full suite: 42/42 passed. Coverage increased from 78% to 82%."
- Include number of tests added, framework used, and before/after coverage if available