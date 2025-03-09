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

- `value` *str* - The username to check.

**Returns**:

- `bool` - True if the username exists, False otherwise.

### `filt_user_data`

```python
@staticmethod    
def filt_user_data(user_data: dict) -> dict:
```

Filters unnecessary attributes from the user data dictionary and ensures it matches the `SUser` model. If the `id` attribute is missing, a temporary UUID (version 1) is assigned and later removed.

**Arguments**:

- `user_data` *dict* - A dictionary containing user-related data.

**Returns**:

- `dict` - A filtered dictionary that adheres to the [`SUser`](modules/schemas/users#`SUser`_Objects) model structure, with unnecessary attributes removed.


### `update_user`

```python
async def update_user(user: User) -> SUser
```

Updates or creates a user based on the provided aiogram User object.

**Arguments**:

- `user` [*User*](https://docs.aiogram.dev/en/v3.13.1/api/types/user.html#module-aiogram.types.user) - The aiogram User object.

**Returns**:

- [`SUser`](schemas/users#`SUser`_Objects) - The updated or created user as an SUser schema.
