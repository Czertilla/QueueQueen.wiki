# bot.messages.messages

## MessageTextBuilder Objects

```python
class MessageTextBuilder()
```

A class responsible for constructing localized message texts with
appropriate markup formatting.

### \_\_init\_\_

```python
def __init__(lang: str | None = None, markup: str = DEFAULT_MARKUP) -> None
```

Initializes a MessageTextBuilder instance.

**Arguments**:

- `lang` _str | None, optional_ - The language for the message.
  Defaults to None (falls back to default).
- `markup` _str, optional_ - The markup format for messages.
  Defaults to `DEFAULT_MARKUP`, that defines once, as [[settings#BOT _PARSE _MOD|BOT_PARSE_MODE]].

### get\_phrase

```python
async def get_phrase(key: str, **kwargs) -> str
```

Retrieves a localized phrase asynchronously.

**Arguments**:

- `key` _str_ - The key identifier for the phrase.
- `**kwargs` - Additional parameters for formatting.

**Returns**:

- `str` - The localized and formatted phrase.

### on\_not\_admin

```python
async def on_not_admin(username: str) -> str
```

Returns a message notifying that the user is not an admin.

**Arguments**:

- `username` _str_ - The username of the non-admin user.

**Returns**:

- `str` - The localized message.

### on\_your\_turn\_ntf

```python
async def on_your_turn_ntf() -> str
```

Returns a notification message when it's the user's turn.

**Returns**:

- `str` - The localized message.

### on\_queue\_list

```python
async def on_queue_list(queue_list: SQueueList) -> str
```

Constructs a message listing the queue's participants.

**Arguments**:

- `queue_list` _[[modules/schemas/queues#SQueueList Objects|SQueueList]]_ - The queue list data.

**Returns**:

- `str` - The formatted queue list message.

### on\_add\_user

```python
async def on_add_user(response: SAddUserResponse) -> str
```

Constructs a message for adding a user to the queue.

**Arguments**:

- `response` _[[modules/schemas/queues#SAddUserResponse Objects|SAddUserResponse]]_ - The response containing user addition
  details.

**Returns**:

- `str` - The localized message.

### on\_remove\_user

```python
async def on_remove_user(response: SRemoveUserResponse) -> str
```

Constructs a message for removing a user from the queue.

**Arguments**:

- `response` _[[modules/schemas/queues#SRemoveUserResponse|SRemoveUserResponse]]_ - The response containing user removal
  details.

**Returns**:

- `str` - The localized message.

### on\_user\_queue\_crud

```python
async def on_user_queue_crud(response: SUserQueueCrudResponse) -> str
```

Constructs a message based on a CRUD operation performed on the queue.

**Arguments**:

- `response` _[[modules/schemas/queues#SUserQueueCrudResponse|SUserQueueCrudResponse]]_ - The response containing queue
  operation details.

**Returns**:

- `str` - The localized message.

### on\_clear\_queue

```python
async def on_clear_queue(queue_id: int | UUID | str | None) -> str
```

Constructs a message indicating a queue has been cleared.

**Arguments**:

- `queue_id` _int | UUID | str | None_ - The queue identifier.

**Returns**:

- `str` - The localized message.
