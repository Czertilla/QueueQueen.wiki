# `database.sqlalchemy`

The `sqlalchemy` package within [`database`](modules/database) contains core implementations for integrating SQLAlchemy as the ORM solution. It includes model definitions, repository patterns, and database engine configurations.

## Structure
- [src/](Modules)[database/](modules/database)sqlalchemy - SQLAlchemy ORM integration
	- [[base]] - base repository for database operations
	- [sqlite](modules/database/sqlite) - Provides an asynchronous `AsyncEngine` configured for SQLite.
	- [pgsql](modules/sqlalchemy/pgsql) - Provides an asynchronous `AsyncEngine` configured for PostgreSQL.


```python
from sqlalchemy.ext.asyncio import async_sessionmaker
from utils.settings import getSettings

match (settings:=getSettings()).DB_DBMS:
    case "sqlite":
        from .sqlite import engine
    case "postgres":
        from .pgsql import engine

new_session = async_sessionmaker(engine, expire_on_commit=False)
```

This approach ensures that the correct database engine is loaded dynamically based on the environment configuration.