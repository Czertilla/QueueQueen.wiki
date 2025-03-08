# `database.sqlalchemy.base`

## `IdMixin` Objects

```python
class IdMixin()
```

Mixin class that provides a UUID primary key for database models.

### `id`

```python
@declared_attr
def id(cls) -> Mapped[UUID]
```

Defines the primary key field as a UUID.

**Returns**:

- `Mapped[UUID]` - A mapped column with a UUID primary key.

## `Base` Objects

```python
class Base(DeclarativeBase, IdMixin)
```

Abstract base class for SQLAlchemy models, including default type mappings.  inheriting from 

**Attributes**:

- `type_annotation_map` _dict_ - Maps Python types to SQLAlchemy types.

## `SQLAlchemyRepository` Objects

```python
class SQLAlchemyRepository(AbstractRepository)
```

Asynchronous repository for performing database operations using SQLAlchemy.

**Attributes**:

- `model` _type\[Base\]_ - The SQLAlchemy model class.
- `logger` _Logger_ - Logger instance for logging SQL operations.

### `__new__`

```python
def __new__(cls, *args: Any, **kwargs: Any) -> "SQLAlchemyRepository"
```

Creates a new repository instance and initializes the logger.

**Returns**:

- `SQLAlchemyRepository` - A new repository instance.

### `__init__`

```python
def __init__(session: AsyncSession) -> None
```

Initializes the repository with an async SQLAlchemy session.

**Arguments**:

- `session` _AsyncSession_ - The SQLAlchemy async session instance.

### `execute`

```python
async def execute(stmt: Any, flush: bool = False) -> Result
```

Executes a given SQLAlchemy statement asynchronously.

**Arguments**:

- `stmt` _Any_ - The SQL statement to execute.
- `flush` _bool, optional_ - Whether to flush the session after
  execution. Defaults to False.

**Returns**:

- `Result` - The execution result.

### `flush`

```python
async def flush() -> None
```

Flushes the current session, synchronizing it with the database.

### `get`

```python
async def get(id: UUID) -> model | None
```

Retrieves a model instance by its primary key.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

  `model` | `None`: The instance if found, otherwise None.

### `get_with_options`

```python
async def get_with_options(id: UUID, options: tuple) -> model | None
```

Retrieves a model instance by its primary key with additional query
options.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.
- `options` _tuple_ - SQLAlchemy query options.

**Returns**:

  `model` | `None`: The instance if found, otherwise None.

### `merge`

```python
async def merge(data_orm: model, flush: bool = False) -> None
```

Merges an instance into the session.

**Arguments**:

- `data_orm` _model_ - The ORM instance to merge.
- `flush` _bool, optional_ - Whether to flush the session after merging.
  Defaults to False.

### `add_one`

```python
async def add_one(data: dict[str, Any]) -> UUID
```

Inserts a new instance into the database and returns its primary key.

**Arguments**:

- `data` _dict[str, Any]_ - The data dictionary for the new instance.

**Returns**:

- `UUID` - The primary key of the created instance.

### `add_n_return`

```python
async def add_n_return(data: dict[str, Any], options: tuple = ()) -> model
```

Inserts a new instance and returns the full model instance.

**Arguments**:

- `data` _dict[str, Any]_ - The data dictionary for the new instance.
- `options` _tuple, optional_ - SQLAlchemy query options. Defaults to ().

**Returns**:

- `model` - The created instance.

### `update`

```python
async def update(data: dict[str, Any], id: UUID) -> Result
```

Updates an existing instance in the database.

**Arguments**:

- `data` _dict[str, Any]_ - The updated data.
- `id` _UUID_ - The primary key of the instance to update.

**Returns**:

- `Result` - The execution result.

### `find_by_id`

```python
async def find_by_id(id: UUID) -> model | None
```

Finds an instance by its primary key.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

  `model` | `None`: The instance if found, otherwise None.

### `find_all`

```python
async def find_all(**filters: Any) -> list[model]
```

Finds all instances that match the given filters.

**Arguments**:

- `**filters` _Any_ - Key-value pairs used to filter results.

**Returns**:

- `list[model]` - A list of matching instances.

### `check_existence`

```python
async def check_existence(id: UUID) -> bool
```

Checks if an instance with the given primary key exists.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

- `bool` - True if the instance exists, otherwise False.

### `delete`

```python
async def delete(id: UUID) -> None
```

Deletes an instance from the database.

**Arguments**:

- `id` _UUID_ - The primary key of the instance to delete.