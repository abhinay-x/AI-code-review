# C++ Coding Standards

## 1. Naming Conventions
- **Variables**: Use `snake_case` for local variables (e.g., `local_variable`).
- **Functions**: Use `PascalCase` or `camelCase` consistently (e.g., `CalculateTotal`).
- **Classes**: Use `PascalCase` (e.g., `MyClass`).
- **Constants**: Use `SCREAMING_SNAKE_CASE` (e.g., `MAX_BUFFER_SIZE`).

## 2. Memory Management
- Avoid `new` and `delete` where possible; use smart pointers (`std::unique_ptr`, `std::shared_ptr`).
- Always start with `std::make_unique` or `std::make_shared`.

## 3. Headers
- Use `#pragma once` as a header guard.
- Include standard library headers using `< >`.
- Include local headers using `" "`.

## 4. Modern C++
- Use `auto` for iterator types or complex template types.
- Use `nullptr` instead of `NULL` or `0`.
- Use `constexpr` for constants known at compile time.
