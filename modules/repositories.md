# `repositories`

## Overview

The `repositories` package contains repository classes responsible for interacting with the database. These repositories provide an abstraction layer over the database operations, ensuring a clean and maintainable architecture for data access.

Repositories serve as an intermediary between the [service](services) layer and the [database](database), encapsulating query logic and providing reusable methods for data retrieval and manipulation.

## Package Structure

- [src/](Modules)repositories/ - package, contains database repositories for each model
    - [queues](modules/repositories/queues) - repository for queue operations
    - [users](modules/repositories/users) - repository for user operations

The `repositories` package consists of multiple repository modules, each corresponding to a specific entity in the system. Each module defines a repository class that extends a base repository and implements specific query methods.

## Best practices

### 1. Override the `model` Attribute

Each repository should define the database model it works with by overriding the `model` attribute. This ensures type safety and consistency when performing queries.

```python
from models._your_ import _Your_ORM
from database import BaseRepo

	class _your_Repository(BaseRepo):
    model = _Your_ORM
```

### 2. Leverage Parent Class Methods

The base repository class ([`BaseRepo`](modules/database/sqlalchemy/base#`SQLAlchemyRepository`_Objects)) provides a set of generic methods such as [`get`](modules/database/sqlalchemy/base#`get`), [`get_with_oprions`](modules/database/sqlalchemy/base#`get_with_options`), etc. Instead of rewriting query logic, use these methods where possible.

```python
async def get_user_by_tgid(self, tgid: int):
	return (
		await self.execute(
			select(UserORM)
			.where(UserORM.tgid == tgid)
		)
	).scalar_one_or_none()
```

### 3. Keep Queries Efficient

Avoid unnecessary queries or fetching excessive amounts of data. Use filtering, pagination, and indexing where applicable to optimize performance.

```python
async def get_active_users(self, limit: int = 100):
    return await self.get_many(filter_by={"is_active": True}, limit=limit)
```

### 4. Maintain a Separate Repository for Each Entity

For better separation of concerns and maintainability, create a distinct repository class for each database entity. Do not mix unrelated entity queries in a single repository.

```python
repositories/
├── users.py  # Handles user-related queries
├── queues.py  # Handles queue-related queries
├── messages.py  # Handles message-related queries
```

### 5. Use Asynchronous Database Calls

Since the application operates asynchronously, ensure that all database queries are performed using async methods to avoid blocking operations.

```python
async def get_user_by_id(self, user_id: UUID):
    return await self.get(user_id)
```

By following these best practices, repositories remain clean, maintainable, and efficient, ensuring a well-structured data access layer for the application.