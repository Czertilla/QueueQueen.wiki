# Units of Work

## Overview

The `units_of_work` package implements the Unit of Work (UOW) pattern to manage database transactions and repository access in an organized and consistent manner. It provides different UOW implementations for various parts of the application.

## Package structure
- [src/](Modules)units_of_work/ - package, contains unit of work classes for managing transactions
    - [\_unit_of_work](modules/units_of_work/unit_of_work) - base unit of work class
    - [[all]] - unit of work for all repositories operations
    - [[user]] - unit of work for user operations


---

## Best Practices

1. **Use separate UOW classes for different repositories**:
    
    - Use `UserUOW` when working with user-related operations.
    - Use `AllUOW` when working with multiple repositories within a single transaction.
2. **Manage database transactions properly**:
    
    - Always use `commit()` to persist changes.
    - Use `rollback()` in case of errors to avoid partial updates.
3. **Utilize the asynchronous context manager**:
    
    ```python
    async with UserUOW() as uow:
        user = await uow.users.get_user(user_id)
        await uow.commit()
    ```
    
4. **Keep UOW instances short-lived**:
    
    - Do not keep UOW instances alive beyond the scope of a request or a unit of work.

This documentation provides an overview of the `units_of_work` package and its best practices for efficient database transaction management.