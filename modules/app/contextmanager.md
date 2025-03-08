# `app.contextmanager`


## `startup`

```python
async def startup(app: FastAPI)
```

Asynchronous startup function for the [`FastAPI`](https://fastapi.tiangolo.com/) application.

This function performs initialization tasks such as setting the Telegram bot webhook,
configuring allowed updates, and potentially initializing a cache (commented out in the code).

**Arguments**:

- `app` [_FastAPI_](https://fastapi.tiangolo.com/reference/fastapi/#fastapi-class) - The [FastAPI](https://fastapi.tiangolo.com/) application instance.

## `shutdown`

```python
async def shutdown(app: FastAPI)
```

Asynchronous shutdown function for the FastAPI application.

This function performs cleanup tasks such as deleting the Telegram bot webhook.

**Arguments**:

- `app` [_FastAPI_](https://fastapi.tiangolo.com/reference/fastapi/#fastapi-class) - The [FastAPI](https://fastapi.tiangolo.com/) application instance.

## `lifespan`

```python
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]
```

Asynchronous context manager for the FastAPI application's lifespan.

This context manager encapsulates the startup and shutdown procedures of the application.
It executes the [startup](#startup) function upon entering the context and the [[#shutdown]] function
upon exiting.

**Arguments**:

- `app` [_FastAPI_](https://fastapi.tiangolo.com/reference/fastapi/#fastapi-class) - The [FastAPI](https://fastapi.tiangolo.com/) application instance.

**Yields**:

- `None` - Yields control to the application during its lifespan.