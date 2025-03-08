# `bot.routers.commands`

## `start`

```python
@router.message(CommandStart())
async def start(message: Message) -> None
```

Handles the `/start` command.

Updates user information, checks if the user is an admin, and sends a response
based on the user's permissions.

**Arguments**:

- `message` _Message_ - The incoming Message object.

## `join`

```python
@router.message(Command("join"))
async def join(message: Message) -> None
```

Handles the`/join` command.

Adds the user to the queue and sends a response with the result.

**Arguments**:

- `message` _Message_ - The incoming Message object.

## `quit`

```python
@router.message(Command("quit"))
async def quit(message: Message, bot: Bot) -> None
```

Handles the `/quit`command.

Removes the user from the queue, notifies the next user in line, and sends a response.

**Arguments**:

- `message` _Message_ - The incoming Message object.
- `bot` _Bot_ - The Bot instance.

## `check`

```python
@router.message(Command("check"))
async def check(message: Message) -> None
```

Handles the `/check` command.

Retrieves and sends the current queue list.

**Arguments**:

- `message` _Message_ - The incoming Message object.

## `clear`

```python
@router.message(Command("clear"))
async def clear(message: Message) -> None
```

Handles the `/clear` command.

Checks if the user is an admin and clears the queue if they are.

**Arguments**:

- `message` _Message_ - The incoming Message object.