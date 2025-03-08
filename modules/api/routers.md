# `api.routers`
### package structure
###### [src/](Modules)[api/](modules/api)routers/
- [[webhook]]

## Overview

The `api.routers` package is responsible for organizing and registering API routes within the application. Each router is defined as a separate module inside this package, making it easy to extend and manage the API structure.

### Automatic Router Inclusion

To include a new router in the application, follow these simple steps:

1. Create a new module inside `api.routers` (e.g., `users.py`).
2. Inside this module, define a variable named `router` as an instance of `APIRouter`.
3. The system will automatically load and register the router using `load_common` without any additional configuration.

Example (`api/routers/users.py`):

```python
from fastapi import APIRouter

router = APIRouter()

@router.get("/users")
def get_users():
    return {"message": "List of users"}
```

The [load_common](imports#load\_commons) mechanism scans the `api.routers` package for modules containing the `router` variable and integrates them into the FastAPI application seamlessly.

---

## Best Practices for Creating Routers and Endpoints

### 1. Follow RESTful Principles

When designing API endpoints, adhere to RESTful best practices:

- **Use proper HTTP methods**:
    - `GET` for retrieving data.
    - `POST` for creating new resources.
    - `PUT` for updating an existing resource.
    - `DELETE` for removing a resource.
- **Use descriptive and consistent naming**:
    - `/users/{user_id}` instead of `/getUserById`.
    - `/orders/{order_id}/items` for nested resources.
- **Return appropriate HTTP status codes**:
    - `200 OK` for successful requests.
    - `201 Created` for new resources.
    - `400 Bad Request` for client-side errors.
    - `404 Not Found` when a resource is missing.
    - `500 Internal Server Error` for unexpected failures.

### 2. Modularization of Routers

Each router should have its corresponding module in the following packages:

- [routers](routers) 
- [schemas](schemas)
- [units_of_work](units_of_work)
- [services](services)
- [models](models)
- [repositories](repositories)

For example, for a `users` router:

- `api/routers/users.py`
- `services/users.py`
- `repositories/users.py`
- `schemas/users.py`

This structure ensures better maintainability, separation of concerns, and scalability.

### 3. Use Dependency Injection

To keep endpoints clean and reusable, utilize FastAPI's dependency injection for services and database access:

`api/dependencies.py`
```python
from typing import Annotated
  
from fastapi import Cookie, Depends
from units_of_work.all import AllUOW
from units_of_work.user import UserUOW
from utils.abstract.unit_of_work import ABCUnitOfWork

UsersUOWDep = Annotated[ABCUnitOfWork, Depends(UserUOW)]
ALLUOWDep = Annotated[ABCUnitOfWork, Depends(AllUOW)]
```

`api/routers/users.py`:
```python
import asyncio
from fastapi import APIRouter
  
from api.auth.auth import fastapi_users
from api.dependencies import UsersUOWDep
from schemas.users import SCheckResponse
from services.users import UserService
  
verified_user = fastapi_users.current_user(verified=True, superuser=False)

users_router = APIRouter(prefix="/user", tags=["user"])
  
@users_router.get("/check/{username}")
async def check_username(
    uow: UsersUOWDep,
    username: str
) -> SCheckResponse:
    await asyncio.sleep(0.2)
    return SCheckResponse(
        username=username,
        exists=(await UserService(uow).check_username(username))
    )
```

This approach promotes testability and reusability by decoupling request handling from business logic.

By following these guidelines, the API remains structured, maintainable, and easily extensible.