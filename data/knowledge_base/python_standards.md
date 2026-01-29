# Python Coding Standards (PEP 8 Simplified)

## Code Layout
- Use 4 spaces per indentation level.
- Limit all lines to a maximum of 79 characters.
- Surround top-level function and class definitions with two blank lines.

## Naming Conventions
- Function names should be lowercase, with words separated by underscores as necessary to improve readability (snake_case).
- Class names should use the CapWords convention (PascalCase).
- Variable names should be lowercase.
- Constants should be all uppercase.

## Comments
- Comments should be complete sentences.
- Block comments generally apply to some (or all) code that follows them, and are indented to the same level as that code.
- Write docstrings for all public modules, functions, classes, and methods.

## Security
- Avoid using `eval()`.
- Do not store passwords in plain text.
- Use parameterized queries for SQL to prevent injection.
