# `repositories.users`

## `UserRepo` Objects

```python
class UserRepo(BaseRepo)
```

Repository for managing [`UserORM`](modules/models/users#`UserORM`_Objects) entities.

### `check_username`

```python
async def check_username(value: str) -> bool
```

Checks if a username exists in the database.

**Arguments**:

- `value` - The username to check.

**Returns**:

  True if the username exists, False otherwise.

### `get_by_tgid`

```python
async def get_by_tgid(tgid: int) -> model
```

Retrieves a user by their Telegram ID.

**Arguments**:

- `tgid` - The Telegram ID of the user.

**Returns**:

  The [`UserORM`](modules/models/users#`UserORM`_Objects) object, or None if not found.

### `get_with_positions`

```python
async def get_with_positions(id: UUID) -> model | None
```

Retrieves a user with their associated positions.

**Arguments**:

- `id` - The UUID of the user.

**Returns**:

  The [`UserORM`](modules/models/users#`UserORM`_Objects) object with positions, or None if not found.
