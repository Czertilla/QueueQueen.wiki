# services.queues

## `QueueService` Objects

```python
class QueueService(BaseService)
```

Service class for managing queue-related operations.

Provides methods for retrieving queue lists, adding users to queues,
removing users from queues, and clearing queues.

### `get_queue_list`

```python
async def get_queue_list(chat_id: int, from_admin: bool = False) -> SQueueList
```

Retrieves the queue list for a given chat.

**Arguments**:

- `chat_id` *int* - The ID of the chat.
- `from_admin` *bool* - Whether the request is from an admin.

**Returns**:

- [`SQueueList`](schemas/queues#`SQueueList`_Objects) - The queue list.

### add\_user

```python
async def add_user(user: SUser, chat_id: int) -> SAddUserResponse
```

Adds a user to the queue.

**Arguments**:

- `user` - The user to add.
- `chat_id` - The ID of the chat.

**Returns**:

- [`SAddUserResponse`](schemas/queues#`SAddUserResponse`_Objects) - The response indicating the result of the
  operation.

### remove\_user

```python
async def remove_user(user: SUser, chat_id: int) -> SRemoveUserResponse
```

Removes a user from the queue.

**Arguments**:

- `user` - The user to remove.
- `chat_id` - The ID of the chat.

**Returns**:

- [`SRemoveUserResponse`](schemas/queues#`SRemoveUserResponse`_Objects) - The response indicating the result of the
  operation.

### clear\_queue

```python
async def clear_queue(chat_id: int) -> UUID | None
```

Clears the queue for a given chat.

**Arguments**:

- `chat_id` - The ID of the chat.

**Returns**:

- `Optional[UUID]` - The ID of the cleared queue, or None if the queue
  does not exist.

 ```python
async def check_position(
	self, 
	target: str | int, 
	chat_id: int
) -> SRemoveUserResponse | None:
```

   Check position in queue for given chat by target username or position number.

  **Arguments**:
  
  - `target` *(str | int)*: Target user's username or position number.

  **Returns**:

- `SRemoveUserResponse`: information about existance queue and user or `None` if some porblems during checking