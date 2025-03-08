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

1. **Use separate UOW classes for different routers requests**:
    
    - Use `UserUOW` when working with user-related operations.
    - Use `AllUOW` when working with multiple repositories within a single transaction.
    - To create a new uow with the set of repositories you need, inherit [`UnitOfWork`](units_of_work/unit_of_work#`UnitOfWork`_Objects) for your class, and extend the [`__aenter__`](units_of_work/unit_of_work#`__aenter__`) method as follows (instead of `_your_repo_`, use the ones defined in [`ABCUnitOfWork`](abstract/unit_of_work#`ABCUnitOfWork '_Objects) attributes):
    ```python
	class _YourClass_UOW(UnitOfWork):
	    async def __aenter__(self):
	        rtrn = await super().__aenter__()
	        # extra repos
	        self._your_repo_ = _YourRepo_(self.session)
	        
	        return rtrn
	```
2. **Manage database transactions properly**:
    
    - Always use [`commit()`](units_of_work/unit_of_work#commit) to persist changes.
    - Use [`rollback()`](units_of_work/unit_of_work#rollback), in case of errors, to avoid partial updates. (Only if you do not use a context manager  for transactions) **`not recommended`**.
3. **Utilize the asynchronous context manager**:
	- You do not need to use [`rollback()`](units_of_work/unit_of_work#rollback), if you using **asynchronous context manager**, because it calls automaticly during [close](units_of_work/unit_of_work#`__aexit__`) context manager
    ```python
    async with UserUOW() as uow:
        user = await uow.users.get_user(user_id)
        await uow.commit()
    ```
    
4. **Keep UOW instances short-lived**:
    
    - Do not keep UOW instances alive beyond the scope of a request or a unit of work.

This documentation provides an overview of the `units_of_work` package and its best practices for efficient database transaction management.