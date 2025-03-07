

<a id="units_of_work.all"></a>
# units\_of\_work.all

<a id="units_of_work.all.QueueRepo"></a>

## QueueRepo

<a id="units_of_work.all.UserRepo"></a>

## UserRepo

<a id="units_of_work.all.UnitOfWork"></a>

## UnitOfWork

<a id="units_of_work.all.AllUOW"></a>

## AllUOW Objects

```python
class AllUOW(UnitOfWork)
```

A specific Unit of Work implementation that provides access to all repositories.

Extends the base UnitOfWork and initializes repositories for users and queues.

<a id="units_of_work.all.AllUOW.__aenter__"></a>

#### \_\_aenter\_\_

```python
async def __aenter__() -> "AllUOW"
```

Enters the asynchronous context, initializes repositories, and returns the instance.

Overrides the base class's __aenter__ method to set up repositories.

**Returns**:

- `AllUOW` - The AllUOW instance.

<a id="units_of_work.user"></a>

# units\_of\_work.user

<a id="units_of_work.user.UserRepo"></a>

## UserRepo

<a id="units_of_work.user.UnitOfWork"></a>

## UnitOfWork

<a id="units_of_work.user.UserUOW"></a>

## UserUOW Objects

```python
class UserUOW(UnitOfWork)
```

A Unit of Work implementation that provides access to the User repository.

Extends the base UnitOfWork and initializes the User repository.

<a id="units_of_work.user.UserUOW.__aenter__"></a>

#### \_\_aenter\_\_

```python
async def __aenter__() -> "UserUOW"
```

Enters the asynchronous context, initializes the User repository, and returns the instance.

Overrides the base class's __aenter__ method to set up the User repository.

**Returns**:

- `UserUOW` - The UserUOW instance.

<a id="units_of_work._unit_of_work"></a>

# units\_of\_work.\_unit\_of\_work

<a id="units_of_work._unit_of_work.new_session"></a>

## new\_session

<a id="units_of_work._unit_of_work.ABCUnitOfWork"></a>

## ABCUnitOfWork

<a id="units_of_work._unit_of_work.getLogger"></a>

## getLogger

<a id="units_of_work._unit_of_work.AsyncSession"></a>

## AsyncSession

<a id="units_of_work._unit_of_work.Any"></a>

## Any

<a id="units_of_work._unit_of_work.logger"></a>

#### logger

<a id="units_of_work._unit_of_work.Count"></a>

## Count Objects

```python
class Count()
```

Simple counter class for demonstration purposes.

<a id="units_of_work._unit_of_work.Count.c"></a>

#### c

<a id="units_of_work._unit_of_work.UnitOfWork"></a>

## UnitOfWork Objects

```python
class UnitOfWork(ABCUnitOfWork)
```

Implementation of the Unit of Work pattern using SQLAlchemy's AsyncSession.

Manages database sessions and transactions.

<a id="units_of_work._unit_of_work.UnitOfWork.__init__"></a>

#### \_\_init\_\_

```python
def __init__()
```

Initializes the UnitOfWork with a new session factory.

<a id="units_of_work._unit_of_work.UnitOfWork.__aenter__"></a>

#### \_\_aenter\_\_

```python
async def __aenter__() -> "UnitOfWork"
```

Enters the asynchronous context and creates a new database session.

**Returns**:

- `UnitOfWork` - The UnitOfWork instance.

<a id="units_of_work._unit_of_work.UnitOfWork.__aexit__"></a>

#### \_\_aexit\_\_

```python
async def __aexit__(*args: Any) -> None
```

Exits the asynchronous context, rolling back the transaction and closing the session.

**Arguments**:

- `*args` - Arguments passed from the context manager.

<a id="units_of_work._unit_of_work.UnitOfWork.commit"></a>

#### commit

```python
async def commit(flush: bool = False) -> None
```

Commits the transaction.

**Arguments**:

- `flush` - Whether to flush the session before committing.

<a id="units_of_work._unit_of_work.UnitOfWork.rollback"></a>

#### rollback

```python
async def rollback() -> None
```

Rolls back the transaction.

<a id="utils"></a>
