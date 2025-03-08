# `database`

The `database` package provides foundational implementations of models and repositories for ORM libraries. It ensures a structured and efficient approach to database management within the project.

## Package Structure

- [src/](Modules)database/ - package, manages database connections and ORM models
    - [sqlalchemy/](modules/database/sqlalchemy) - SQLAlchemy ORM integration
        - [[base]] - base repository for database operations
        - [sqlite](modules/database/sqlite) - SQLite-specific configurations
        - [pgsql](modules/sqlalchemy/pgsql) - PostgreSQL-specific configurations

## Usage

The package exports the following components with aliasing to maintain abstraction:

```python
from .sqlalchemy.base import (
    Base,
    IdMixin,
    SQLAlchemyRepository as BaseRepo
)
```

These components provide the necessary infrastructure for defining and managing database models and repositories in a unified manner.

---


## Best Practices

- Use `IdMixin` to maintain consistency in model primary keys.
- Extend `SQLAlchemyRepository` for implementing repository patterns.
- Rely on conditional imports to maintain flexibility across different DBMS configurations.
- Utilize `new_session` for creating database sessions in an asynchronous context.