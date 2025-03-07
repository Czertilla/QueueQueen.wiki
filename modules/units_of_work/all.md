# units_of_work.all

## `AllUOW` Objects

```python
class AllUOW(UnitOfWork)
```

A specific Unit of Work implementation that provides access to all repositories.

- Extends the base `UnitOfWork`.
- Initializes repositories for users and queues.

### `__aenter__`

```python
async def __aenter__() -> "AllUOW"
```

- Enters the asynchronous context, initializes repositories, and returns the instance.
- Overrides the base class's `__aenter__` method.

**Returns**:

- `AllUOW` - The AllUOW instance.

---

