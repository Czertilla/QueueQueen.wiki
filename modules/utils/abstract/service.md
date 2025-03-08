# `utils.abstract.service`

## `BaseService` Objects

```python
class BaseService()
```

Base service class for application services.

Provides a common interface for services that require a Unit of Work.

**Attributes**:

- `uow` [_ABCUnitOfWork_](utils/abstract/unit_of_work#`ABCUnitOfWork`_Objects) - The Unit of Work instance used by the service.

### `__init__`

```python
def __init__(uow: ABCUnitOfWork) -> None
```

Initializes the `BaseService` with a Unit of Work.

**Arguments**:

- `uow` [_ABCUnitOfWork_](utils/abstract/unit_of_work#`ABCUnitOfWork`_Objects) - The Unit of Work instance.
