# utils.abstract.repository

## `AbstractRepository` Objects

```python
class AbstractRepository(ABC)
```

Abstract base class for repository implementations.

Defines the interface for common data access operations.

### `add_one`

```python
@abstractmethod
async def add_one(*args: Any, **kwargs: Any) -> Any
```

Adds a single entity to the repository.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The added entity.

### `add_n_return`

```python
@abstractmethod
async def add_n_return(*args: Any, **kwargs: Any) -> Any
```

Adds multiple entities to the repository and returns the result.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The result of the add operation.

### `find_by_id`

```python
@abstractmethod
async def find_by_id(id: Any) -> Any | None
```

Finds an entity by its ID.

**Arguments**:

- `id` - The ID of the entity.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The found entity, or None if not found.

### `check_existence`

```python
@abstractmethod
async def check_existence(*args: Any, **kwargs: Any) -> bool
```

Checks if an entity exists based on given criteria.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  True if the entity exists, False otherwise.

### `merge`

```python
@abstractmethod
async def merge(*args: Any, **kwargs: Any) -> Any
```

Merges an entity with existing data.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The merged entity.
