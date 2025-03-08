# `repositories.queues`

## `QueueRepo` Objects

```python
class QueueRepo(BaseRepo)
```

Repository class for handling queue-related database operations.

### `get_by_chat_id`

```python
async def get_by_chat_id(chat_id: int) -> model | None
```

Retrieves a queue by its chat ID.

**Arguments**:

- `chat_id` - The chat ID associated with the queue.

**Returns**:

  The queue instance if found, otherwise None.

### `get_with_positions`

```python
async def get_with_positions(id: UUID) -> model | None
```

Retrieves a queue with its positions preloaded.

**Arguments**:

- `id` - The UUID of the queue.

**Returns**:

  The [`QueueORM`](modules/models/queues#`QueueORM`_Objects) instance with positions if found, otherwise None.

### `get_position`

```python
async def get_position(queue_id: UUID, user_id: UUID) -> PositionORM | None
```

Retrieves a position in a queue for a specific user.

**Arguments**:

- `queue_id` - The UUID of the queue.
- `user_id` - The UUID of the user.

**Returns**:

  The [`PositionORM`](modules/models/positions#`PositionORM`_Objects) instance if found, otherwise None.

### `add_position`

```python
async def add_position(queue: model, user_id: UUID) -> int
```

Adds a user to the queue if they are not already in it.

**Arguments**:

- `queue` - The queue instance.
- `user_id` - The UUID of the user.

**Returns**:

  The position of the user in the queue, or -1 if they are
  already in it.

### `remove_position`

```python
async def remove_position(
	queue: model,
    user_id: UUID
) -> tuple[bool, int | None]
```

Removes a user's position from the queue.

**Arguments**:

- `queue` - The queue instance.
- `user_id` - The UUID of the user whose position should be removed.

**Returns**:

  A tuple containing:

- A boolean indicating whether the removal was successful.
- The Telegram ID of the next user in line if applicable,
  otherwise None.

### `clear`

```python
async def clear(queue_id: UUID) -> None
```

Clears all positions from a queue.

**Arguments**:

- `queue_id` - The UUID of the queue to be cleared.