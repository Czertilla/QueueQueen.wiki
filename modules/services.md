# `services`

## Overview

The `services` package contains business logic for the application. It provides an abstraction layer between the [API](modules/api) and [database](modules/repositiories), ensuring that operations are performed in a structured and reusable manner. Each service corresponds to a specific domain and interacts with the unit of work pattern to manage database transactions.

## Package Structure

- [src/](Modules)services/ - package, contains business logic and orchestration
    - [queues](modules/services/queues) - queue-related services
    - [users](modules/services/users) - user-related services

## Best Practices

### Example
[`services.UserService.__update_user__`](services/users#`update_user`)
```python
async def update_user(self, user: User) -> SUser:
        """
        Updates or creates a user based on the provided aiogram User object.
  
        Args:
            user: The aiogram User object.
  
        Returns:
            SUser: The updated or created user as an SUser schema.
        """
        response: SUser
        logger.debug(f"updating data for {user=}")
        async with self.uow:
            user_data: dict = user.model_dump()
            user_data.update({"tgid": user_data.pop("id")})
            user_model = await self.uow.users.get_by_tgid(user.id)
            if isinstance(user_model, UserORM):
                logger.debug(f"data for {user=} already exists")
                user_data.update({"id": user_model.id})
                logger.debug(f"filtering unnecessary attributes for {user=}")
                user_data = SUser(**user_data).model_dump()
                await self.uow.users.update(user_data, user_model.id)
            else:
                logger.debug(f"data for {user=} not exists yet")
                user_model = await self.uow.users.add_n_return(user_data)
            response = SUser.model_validate(user_model)
            await self.uow.commit(True)
        logger.debug(f"after update {user=} got {response=}")
        return response
```

### 1. **Use Asynchronous Context Managers**

- Always use `async with self.uow:` to ensure transactions are managed correctly and prevent resource leaks.

### 2. **Return Schema Models**

- Service methods should return [Pydantic](https://pydantic.dev/) schema objects instead of raw database [models](modules/models) to maintain a clear contract between services and [API](modules/api) layers.

### 3. **Separation of Concerns**

- Services should not contain API-specific logic (e.g., request validation) or database-specific logic (e.g., SQL queries). They should only handle business logic.

### 4. **Optimize Business Logic**

- Minimize database queries by retrieving and processing data efficiently.
- Avoid unnecessary loops or redundant data fetches.

### 5. **Use Separate Modules for Each Service**

- When adding a new service, create a dedicated module in the `services` package.
- The service name should reflect its domain (e.g., [`QueueService`](services/users#`QueueService`_Objects) for queue management).

### 6. **Ensure Logging and Error Handling**

- Log important operations and errors to facilitate debugging.
- Use structured logging with meaningful messages.

### 7. **Follow Dependency Injection Principles**

- Pass dependencies explicitly (e.g., [`UnitOfWork`](modules/units_of_work/unit_of_work#`UnitOfWork`_Objects)) instead of hardcoding them inside the service class.

By following these principles, the `services` package remains modular, scalable, and easy to maintain.

### Aditing new Service
use this template to create new `Service` class:
```python
from logging import getLogger
from utils.abstract.service import BaseService
  
logger = getLogger(__name__)
  
class _Your_Service(BaseService):
	...
```