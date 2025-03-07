# `units_of_work.user`

## `UserUOW` Objects

```python
class UserUOW(UnitOfWork)
```

A Unit of Work implementation that provides access to the User repository.

- Extends the base `UnitOfWork`.
- Initializes the User repository.

### `__aenter__`

```python
async def __aenter__() -> "UserUOW"
```

- Enters the asynchronous context, initializes the User repository, and returns the instance.
- Overrides the base class's `__aenter__` method.

**Returns**:

- `UserUOW` - The UserUOW instance.
