# utils.abstract.unit\_of\_work

## `ABCUnitOfWork` Objects

```python
class ABCUnitOfWork(ABC)
```

Abstract base class for Unit of Work implementations.

Defines the interface for managing repositories and transactions. Contains all not initialized repositories for all units of work. If you created new one, just add it as atribute, like other.

**Attributes**:

- `users` _Type[UserRepo]_ - The repository class for user-related operations.
- `queues` _Type[QueueRepo]_ - The repository class for queue-related operations.

### `__init__`

```python
@abstractmethod
def __init__()
```

Initializes the Unit of Work.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### `__aenter__`

```python
@abstractmethod
async def __aenter__()
```

Enters the asynchronous context.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### `__aexit__`

```python
@abstractmethod
async def __aexit__(*args)
```

Exits the asynchronous context.

**Arguments**:

- `*args` - Arguments passed from the context manager.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### `commit`

```python
@abstractmethod
async def commit()
```

Commits the transaction.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### `rollback`

```python
@abstractmethod
async def rollback()
```

Rolls back the transaction.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.
