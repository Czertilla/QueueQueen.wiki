# repositories.users

## UserRepo Objects

```python
class UserRepo(BaseRepo)
```

Repository for managing UserORM entities.

### check\_username

```python
async def check_username(value: str) -> bool
```

Checks if a username exists in the database.

**Arguments**:

- `value` - The username to check.

**Returns**:

  True if the username exists, False otherwise.

### get\_by\_tgid

```python
async def get_by_tgid(tgid: int) -> model
```

Retrieves a user by their Telegram ID.

**Arguments**:

- `tgid` - The Telegram ID of the user.

**Returns**:

  The UserORM object, or None if not found.

### get\_with\_positions

```python
async def get_with_positions(id: UUID) -> model | None
```

Retrieves a user with their associated positions.

**Arguments**:

- `id` - The UUID of the user.

**Returns**:

  The UserORM object with positions, or None if not found.
