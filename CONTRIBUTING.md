## Introduction

Welcome to the project! This document provides guidelines for contributing to the codebase, ensuring consistency, maintainability, and adherence to best practices across the project. Please read this before making contributions.

## General Guidelines

### Code Consistency

- Follow the project's established **Best Practices** across different modules.
- Use **type hints** to improve readability and maintainability.
- Ensure that **docstrings** are present in public methods and classes (See [Best Practices](67c6221b-b354-8008-b812-61d5fa296e97#best-practices)).
- Follow the **Single Responsibility Principle** — each module, class, and function should have a well-defined purpose.

### Async Code and Performance

- Prefer **async functions** and **context managers** where applicable.
- When working with services and repositories, leverage existing async implementations to avoid blocking I/O.
- Optimize **business logic execution** by minimizing database queries and reducing redundant computations.

## Best Practices References

re are the basic principles of Best Practice for this project. You can see more about Best Practices [here](BestPractices)

### Services

- Use **asynchronous context managers** to ensure proper resource management.
- Always return **schema-based** data structures rather than raw database objects.
- Keep business logic **efficient** and avoid unnecessary computations.
- See full guidelines in [Services Best Practices](modules/services#Best_Practices).

### Repositories

- Always override the `model` attribute when defining repositories.
- Leverage methods from the **base repository** ([`BaseRepo`](modules/database/)) instead of reinventing database operations.
- Avoid mixing repository logic with business logic—repositories should only handle **database interactions**.
- See more details in [Repositories Best Practices](modules/repositories#Best_Practices).

### Utilities

- Ensure that new utilities are **properly categorized**:
    - Abstract classes and interfaces belong in [`abstract`](modules/utils/abstract).
    - Reusable mixins should go into [`mixins`](modules/utils/mixins).
    - Enums should be placed inside [`enums`](modules/utils/enums).
- When extending a **module** to a **package**, follow the correct **modularization** process (see [Utilities Best Practices](modules/utils#Best_Practices)).

### Database Layer

- ORM models should follow a **clear separation** between business logic and persistence.
- When extending database support (e.g., adding a new DBMS), implement a new `AsyncEngine` generator.
- Ensure conditional imports for different database backends (see [Database Best Practices](modules/database#Best_Practices)).

## Contribution Workflow

### 1. Fork and Clone the Repository

Clone the project and create a new feature branch:

```sh
# Clone the repo
git clone https://github.com/Czertilla/QueueQueen.git
cd QueueQueen
# Create a new branch
git checkout -b feature-<feature-name>
```

### 2. Implement Changes

- Follow the **Best Practices** and maintain consistency.
- Write **tests** for new features where applicable.

### 3. Lint and Format Code

Ensure code is formatted and checked before committing. For example with [flake](https://flake8.pycqa.org/en/latest/index.html) and [black](https://black.readthedocs.io/en/stable/getting_started.html):

```sh
# Run linters
flake8 <your module or package>
# Format code with black
black <your module or package>
```

Do not commit `black` changes in not your scope.

### 4. Commit and Push

When creating commits, follow the [Conventional commits](https://www.conventionalcommits.org/en/v1.0.0/)

```sh
git add .
git commit -m "feat: added <feature-name>"
git push origin feature-<feature-name>
```

### 5. Submit a Pull Request

Open a Pull Request (PR) and provide a clear description of changes made. Ensure your PR:

- Has a meaningful title summarizing the change.
- References any relevant issues or discussions.
- Includes a concise and clear description of the changes and their purpose.
- Passes all tests and follows linting rules before submission.
- Requests reviews from relevant contributors or maintainers.
- Provides additional context if required, such as screenshots or performance comparisons.

## Naming Conventions

Maintaining consistent naming conventions is critical for readability and maintainability. Follow these rules:

- **Variables and Functions**: Use `snake_case` for variable and function names (e.g., `process_data`). Use infinitives of verbs, that succinctly reflect the essence of the function.
- **Classes**: Use `PascalCase` for class names (e.g., `DataProcessor`). Use singular nouns, that briefly reflect the essence of the class.
- **Constants**: Use `UPPER_SNAKE_CASE` for constants (e.g., `DEFAULT_TIMEOUT`). Use leniency from scope to attributes, for example [`BOT_PARSE_MODE`](modules/utils/settings#`BOT_PARSE_MOD`)
- **Modules and Packages**: Use `lowercase_with_underscores` for module and package names (e.g., `data_loader`).
- **Database Models**: Follow ORM conventions, using `PascalCase` with `ORM` suffix (e.g, `UserORM`) for model class names and `snake_case` for table names.
- **Pydantic Schemas**: Use `PascalCase` with `S` (schema) prefix, like `SUser`
- **Repositories**: Use `PascalCase` with `Repo` (repository) suffix, like `UserRepo`
- **Units of Work**: Use `PascalCase` with `UOW` (unit of work) suffix, like `UserUOW`
- **Environment Variables**: Use `UPPER_SNAKE_CASE` for environment variables (e.g., `DATABASE_URL`).

## Summary

By following these guidelines, contributors can help maintain a clean, efficient, and scalable codebase. Thank you for your contributions!