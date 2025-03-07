# `units_of_work._unit_of_work`

## `UnitOfWork` Objects

```python
class UnitOfWork(ABCUnitOfWork)
```

Implementation of the Unit of Work pattern using SQLAlchemy's `AsyncSession`.

- Manages database sessions and transactions.

### `__init__`

```python
def __init__()
```

- Initializes the `UnitOfWork` with a new session factory.

### `__aenter__`

```python
async def __aenter__() -> "UnitOfWork"
```

- Enters the asynchronous context and creates a new database session.

**Returns**:

- `UnitOfWork` - The UnitOfWork instance.

### `__aexit__`

```python
async def __aexit__(*args: Any) -> None
```

- Exits the asynchronous context, rolling back the transaction and closing the session.

**Arguments**:

- `*args` - Arguments passed from the context manager.

### `commit`

```python
async def commit(flush: bool = False) -> None
```

- Commits the transaction.

**Arguments**:

- `flush` - Whether to flush the session before committing.

### `rollback`

```python
async def rollback() -> None
```

- Rolls back the transaction.
