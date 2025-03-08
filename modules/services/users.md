# services.users

## `UserService` Objects

```python
class UserService(BaseService)
```

Service class for managing user-related operations.

Provides methods for checking usernames and updating user information.

### `check_username`

```python
async def check_username(value: str) -> bool
```

Checks if a username exists.

**Arguments**:

- `value` - The username to check.

**Returns**:

- `bool` - True if the username exists, False otherwise.

### `update_user`

```python
async def update_user(user: User) -> SUser
```

Updates or creates a user based on the provided aiogram User object.

**Arguments**:

- `user` - The aiogram User object.

**Returns**:

- [`SUser`](schemas/users#`SUser`_Objects) - The updated or created user as an SUser schema.
