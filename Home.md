Welcome to the QueueQueen wiki!


`<a id="main"></a>`

# main

`<a id="api"></a>`

# api

`<a id="api.dependencies"></a>`

# api.dependencies

`<a id="api.routers.webhook"></a>`

# api.routers.webhook

`<a id="api.routers.webhook.webhook"></a>`

#### webhook

```python
@router.post("")
async def webhook(request: Request) -> None
```

Handles incoming Telegram updates via webhook.

Validates the request JSON as an aiogram Update model and feeds it
to the aiogram Dispatcher.

**Arguments**:

- `request` - The FastAPI Request object containing the update data.

`<a id="api.routers"></a>`

# api.routers

`<a id="app"></a>`

# app

`<a id="app.app"></a>`

# app.app

`<a id="app.config"></a>`

# app.config

`<a id="app.config.Settings"></a>`

## Settings Objects

```python
class Settings(Settings, SingletonMixin)
```

Application settings class, inheriting from `Settings` and `SingletonMixin`.

This class provides application-specific settings, including the application name
and presets for the FastAPI application. It ensures that only one instance of
the settings object is created due to the `SingletonMixin`.

**Attributes**:

- `app_name` _str_ - The name of the application, retrieved from global settings.
- `app_presets` _dict_ - A dictionary containing presets for the FastAPI application,
  including the title and lifespan context manager.

`<a id="app.contextmanager"></a>`

# app.contextmanager

`<a id="app.contextmanager.startup"></a>`

#### startup

```python
async def startup(app: FastAPI)
```

Asynchronous startup function for the FastAPI application.

This function performs initialization tasks such as setting the Telegram bot webhook,
configuring allowed updates, and potentially initializing a cache (commented out in the code).

**Arguments**:

- `app` _FastAPI_ - The FastAPI application instance.

`<a id="app.contextmanager.shutdown"></a>`

#### shutdown

```python
async def shutdown(app: FastAPI)
```

Asynchronous shutdown function for the FastAPI application.

This function performs cleanup tasks such as deleting the Telegram bot webhook.

**Arguments**:

- `app` _FastAPI_ - The FastAPI application instance.

`<a id="app.contextmanager.lifespan"></a>`

#### lifespan

```python
@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]
```

Asynchronous context manager for the FastAPI application's lifespan.

This context manager encapsulates the startup and shutdown procedures of the application.
It executes the `startup` function upon entering the context and the `shutdown` function
upon exiting.

**Arguments**:

- `app` _FastAPI_ - The FastAPI application instance.

**Yields**:

- `None` - Yields control to the application during its lifespan.

`<a id="bot"></a>`

# bot

`<a id="bot.bot"></a>`

# bot.bot

`<a id="bot.messages.localization"></a>`

# bot.messages.localization

`<a id="bot.messages.localization.Localization"></a>`

## Localization Objects

```python
class Localization()
```

Handles localization and caching for translated strings.

**Attributes**:

- `cache` _aiocache.Cache_ - cache instanse
- `TTL` _int_ - default Time-to-live for cached translations from settings
  Defaults to `TTL_SECONDS` from settings

`<a id="bot.messages.localization.Localization.__init__"></a>`

#### \_\_init\_\_

```python
def __init__(default_lang: str = "en", ttl: int = TTL) -> None
```

Initializes the Localization instance.

**Arguments**:

- `default_lang` _str, optional_ - Default language for translations.
  Defaults to "en".
- `ttl` _int, optional_ - Time-to-live for cached translations.
  Defaults to `TTL` attribute.

`<a id="bot.messages.localization.Localization.__repr__"></a>`

#### \_\_repr\_\_

```python
def __repr__() -> str
```

Returns a string representation of the Localization instance.

**Returns**:

- `str` - A formatted string containing the class name, default language, and TTL.

`<a id="bot.messages.localization.Localization.get"></a>`

#### get

```python
async def get(key: str,
              lang: str | None = None,
              markup: str = "HTML",
              **kwargs: Any) -> str
```

Retrieves a localized string asynchronously. Uses caching to improve performance.

**Arguments**:

- `key` _str_ - The translation key.
- `lang` _str, optional_ - The language for the translation.
  Defaults to `None`, which falls back to `default_lang`.
- `markup` _str, optional_ - The format for the translation key.
  Defaults to "HTML".
- `**kwargs` _Any_ - Additional parameters for formatting.

**Returns**:

- `str` - The translated string.

`<a id="bot.messages.messages"></a>`

# bot.messages.messages

`<a id="bot.messages.messages.MessageTextBuilder"></a>`

## MessageTextBuilder Objects

```python
class MessageTextBuilder()
```

A class responsible for constructing localized message texts with
appropriate markup formatting.

`<a id="bot.messages.messages.MessageTextBuilder.__init__"></a>`

#### \_\_init\_\_

```python
def __init__(lang: str | None = None, markup: str = DEFAULT_MARKUP) -> None
```

Initializes a MessageTextBuilder instance.

**Arguments**:

- `lang` _str | None, optional_ - The language for the message.
  Defaults to None (falls back to default).
- `markup` _str, optional_ - The markup format for messages.
  Defaults to `DEFAULT_MARKUP`.

`<a id="bot.messages.messages.MessageTextBuilder.get_phrase"></a>`

#### get\_phrase

```python
async def get_phrase(key: str, **kwargs) -> str
```

Retrieves a localized phrase asynchronously.

**Arguments**:

- `key` _str_ - The key identifier for the phrase.
- `**kwargs` - Additional parameters for formatting.

**Returns**:

- `str` - The localized and formatted phrase.

`<a id="bot.messages.messages.MessageTextBuilder.on_not_admin"></a>`

#### on\_not\_admin

```python
async def on_not_admin(username: str) -> str
```

Returns a message notifying that the user is not an admin.

**Arguments**:

- `username` _str_ - The username of the non-admin user.

**Returns**:

- `str` - The localized message.

`<a id="bot.messages.messages.MessageTextBuilder.on_your_turn_ntf"></a>`

#### on\_your\_turn\_ntf

```python
async def on_your_turn_ntf() -> str
```

Returns a notification message when it's the user's turn.

**Returns**:

- `str` - The localized message.

`<a id="bot.messages.messages.MessageTextBuilder.on_queue_list"></a>`

#### on\_queue\_list

```python
async def on_queue_list(queue_list: SQueueList) -> str
```

Constructs a message listing the queue's participants.

**Arguments**:

- `queue_list` _SQueueList_ - The queue list data.

**Returns**:

- `str` - The formatted queue list message.

`<a id="bot.messages.messages.MessageTextBuilder.on_add_user"></a>`

#### on\_add\_user

```python
async def on_add_user(response: SAddUserResponse) -> str
```

Constructs a message for adding a user to the queue.

**Arguments**:

- `response` _SAddUserResponse_ - The response containing user addition
  details.

**Returns**:

- `str` - The localized message.

`<a id="bot.messages.messages.MessageTextBuilder.on_remove_user"></a>`

#### on\_remove\_user

```python
async def on_remove_user(response: SRemoveUserResponse) -> str
```

Constructs a message for removing a user from the queue.

**Arguments**:

- `response` _SRemoveUserResponse_ - The response containing user removal
  details.

**Returns**:

- `str` - The localized message.

`<a id="bot.messages.messages.MessageTextBuilder.on_user_queue_crud"></a>`

#### on\_user\_queue\_crud

```python
async def on_user_queue_crud(response: SUserQueueCrudResponse) -> str
```

Constructs a message based on a CRUD operation performed on the queue.

**Arguments**:

- `response` _SUserQueueCrudResponse_ - The response containing queue
  operation details.

**Returns**:

- `str` - The localized message.

`<a id="bot.messages.messages.MessageTextBuilder.on_clear_queue"></a>`

#### on\_clear\_queue

```python
async def on_clear_queue(queue_id: int | UUID | str | None) -> str
```

Constructs a message indicating a queue has been cleared.

**Arguments**:

- `queue_id` _int | UUID | str | None_ - The queue identifier.

**Returns**:

- `str` - The localized message.

`<a id="bot.routers.commands"></a>`

# bot.routers.commands

`<a id="bot.routers.commands.start"></a>`

#### start

```python
@router.message(CommandStart())
async def start(message: Message) -> None
```

Handles the /start command.

Updates user information, checks if the user is an admin, and sends a response
based on the user's permissions.

**Arguments**:

- `message` _Message_ - The incoming Message object.

`<a id="bot.routers.commands.join"></a>`

#### join

```python
@router.message(Command("join"))
async def join(message: Message) -> None
```

Handles the /join command.

Adds the user to the queue and sends a response with the result.

**Arguments**:

- `message` _Message_ - The incoming Message object.

`<a id="bot.routers.commands.quit"></a>`

#### quit

```python
@router.message(Command("quit"))
async def quit(message: Message, bot: Bot) -> None
```

Handles the /quit command.

Removes the user from the queue, notifies the next user in line, and sends a response.

**Arguments**:

- `message` _Message_ - The incoming Message object.
- `bot` _Bot_ - The Bot instance.

`<a id="bot.routers.commands.check"></a>`

#### check

```python
@router.message(Command("check"))
async def check(message: Message) -> None
```

Handles the /check command.

Retrieves and sends the current queue list.

**Arguments**:

- `message` _Message_ - The incoming Message object.

`<a id="bot.routers.commands.clear"></a>`

#### clear

```python
@router.message(Command("clear"))
async def clear(message: Message) -> None
```

Handles the /clear command.

Checks if the user is an admin and clears the queue if they are.

**Arguments**:

- `message` _Message_ - The incoming Message object.

`<a id="bot.routers"></a>`

# bot.routers

`<a id="database"></a>`

# database

`<a id="database.sqlalchemy.base"></a>`

# database.sqlalchemy.base

`<a id="database.sqlalchemy.base.IdMixin"></a>`

## IdMixin Objects

```python
class IdMixin()
```

Mixin class that provides a UUID primary key for database models.

`<a id="database.sqlalchemy.base.IdMixin.id"></a>`

#### id

```python
@declared_attr
def id(cls) -> Mapped[UUID]
```

Defines the primary key field as a UUID.

**Returns**:

- `Mapped[UUID]` - A mapped column with a UUID primary key.

`<a id="database.sqlalchemy.base.Base"></a>`

## Base Objects

```python
class Base(DeclarativeBase, IdMixin)
```

Abstract base class for SQLAlchemy models, including default type mappings.

**Attributes**:

- `type_annotation_map` _dict_ - Maps Python types to SQLAlchemy types.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository"></a>`

## SQLAlchemyRepository Objects

```python
class SQLAlchemyRepository(AbstractRepository)
```

Asynchronous repository for performing database operations using SQLAlchemy.

**Attributes**:

- `model` _type[Base]_ - The SQLAlchemy model class.
- `logger` _Logger_ - Logger instance for logging SQL operations.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.__new__"></a>`

#### \_\_new\_\_

```python
def __new__(cls, *args: Any, **kwargs: Any) -> "SQLAlchemyRepository"
```

Creates a new repository instance and initializes the logger.

**Returns**:

- `SQLAlchemyRepository` - A new repository instance.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.__init__"></a>`

#### \_\_init\_\_

```python
def __init__(session: AsyncSession) -> None
```

Initializes the repository with an async SQLAlchemy session.

**Arguments**:

- `session` _AsyncSession_ - The SQLAlchemy async session instance.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.execute"></a>`

#### execute

```python
async def execute(stmt: Any, flush: bool = False) -> Result
```

Executes a given SQLAlchemy statement asynchronously.

**Arguments**:

- `stmt` _Any_ - The SQL statement to execute.
- `flush` _bool, optional_ - Whether to flush the session after
  execution. Defaults to False.

**Returns**:

- `Result` - The execution result.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.flush"></a>`

#### flush

```python
async def flush() -> None
```

Flushes the current session, synchronizing it with the database.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.get"></a>`

#### get

```python
async def get(id: UUID) -> model | None
```

Retrieves a model instance by its primary key.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

  model | None: The instance if found, otherwise None.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.get_with_options"></a>`

#### get\_with\_options

```python
async def get_with_options(id: UUID, options: tuple) -> model | None
```

Retrieves a model instance by its primary key with additional query
options.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.
- `options` _tuple_ - SQLAlchemy query options.

**Returns**:

  model | None: The instance if found, otherwise None.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.merge"></a>`

#### merge

```python
async def merge(data_orm: model, flush: bool = False) -> None
```

Merges an instance into the session.

**Arguments**:

- `data_orm` _model_ - The ORM instance to merge.
- `flush` _bool, optional_ - Whether to flush the session after merging.
  Defaults to False.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.add_one"></a>`

#### add\_one

```python
async def add_one(data: dict[str, Any]) -> UUID
```

Inserts a new instance into the database and returns its primary key.

**Arguments**:

- `data` _dict[str, Any]_ - The data dictionary for the new instance.

**Returns**:

- `UUID` - The primary key of the created instance.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.add_n_return"></a>`

#### add\_n\_return

```python
async def add_n_return(data: dict[str, Any], options: tuple = ()) -> model
```

Inserts a new instance and returns the full model instance.

**Arguments**:

- `data` _dict[str, Any]_ - The data dictionary for the new instance.
- `options` _tuple, optional_ - SQLAlchemy query options. Defaults to ().

**Returns**:

- `model` - The created instance.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.update"></a>`

#### update

```python
async def update(data: dict[str, Any], id: UUID) -> Result
```

Updates an existing instance in the database.

**Arguments**:

- `data` _dict[str, Any]_ - The updated data.
- `id` _UUID_ - The primary key of the instance to update.

**Returns**:

- `Result` - The execution result.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.find_by_id"></a>`

#### find\_by\_id

```python
async def find_by_id(id: UUID) -> model | None
```

Finds an instance by its primary key.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

  model | None: The instance if found, otherwise None.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.find_all"></a>`

#### find\_all

```python
async def find_all(**filters: Any) -> list[model]
```

Finds all instances that match the given filters.

**Arguments**:

- `**filters` _Any_ - Key-value pairs used to filter results.

**Returns**:

- `list[model]` - A list of matching instances.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.check_existence"></a>`

#### check\_existence

```python
async def check_existence(id: UUID) -> bool
```

Checks if an instance with the given primary key exists.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

- `bool` - True if the instance exists, otherwise False.

`<a id="database.sqlalchemy.base.SQLAlchemyRepository.delete"></a>`

#### delete

```python
async def delete(id: UUID) -> None
```

Deletes an instance from the database.

**Arguments**:

- `id` _UUID_ - The primary key of the instance to delete.

`<a id="database.sqlalchemy.pgsql"></a>`

# database.sqlalchemy.pgsql

`<a id="database.sqlalchemy.sqlite"></a>`

# database.sqlalchemy.sqlite

`<a id="database.sqlalchemy"></a>`

# database.sqlalchemy

`<a id="loggers"></a>`

# loggers

`<a id="loggers.config"></a>`

# loggers.config

`<a id="loggers.config.ColorizedFormatter"></a>`

## ColorizedFormatter Objects

```python
class ColorizedFormatter(logging.Formatter)
```

Formatter for colorized log messages

`<a id="loggers.config.ColorizedFormatter.format"></a>`

#### format

```python
def format(record: logging.LogRecord) -> str
```

Formats the log record with color based on the log level

`<a id="loggers.config.JSONFormatter"></a>`

## JSONFormatter Objects

```python
class JSONFormatter(logging.Formatter)
```

Formatter for JSONL logs

`<a id="loggers.config.JSONFormatter.format"></a>`

#### format

```python
def format(record: logging.LogRecord) -> str
```

Formats the log record as a JSON string.

`<a id="loggers.config.setup"></a>`

#### setup

```python
def setup()
```

Loads the logging configuration and creates necessary directories

`<a id="loggers.formats"></a>`

# loggers.formats

`<a id="loggers.handlers"></a>`

# loggers.handlers

`<a id="loggers.handlers.GzipTimedRotatingFileHandler"></a>`

## GzipTimedRotatingFileHandler Objects

```python
class GzipTimedRotatingFileHandler(TimedRotatingFileHandler)
```

Timed rotating file handler with automatic gzip compression.

`<a id="loggers.handlers.GzipTimedRotatingFileHandler.doRollover"></a>`

#### doRollover

```python
def doRollover()
```

Compresses the rotated log file using gzip.

`<a id="models"></a>`

# models

`<a id="models.positions"></a>`

# models.positions

`<a id="models.positions.PositionORM"></a>`

## PositionORM Objects

```python
class PositionORM(Base, TimestampMixin)
```

SQLAlchemy model representing a position in a queue.

**Attributes**:

- `user_id` _UUID_ - The UUID of the user, foreign key referencing users.id.
- `queue_id` _UUID_ - The UUID of the queue, foreign key referencing queues.id.
- `user` _UserORM_ - The user associated with the position.
- `queue` _QueueORM_ - The queue associated with the position.
- `position` _int | None_ - The position number in the queue, can be None.

`<a id="models.queues"></a>`

# models.queues

`<a id="models.queues.QueueORM"></a>`

## QueueORM Objects

```python
class QueueORM(Base)
```

SQLAlchemy model representing a queue.

**Attributes**:

- `chat_id` _int | None_ - The chat ID associated with the queue, can be None.
- `positions` _list[PositionORM]_ - A list of positions in the queue.

`<a id="models.users"></a>`

# models.users

`<a id="models.users.UserORM"></a>`

## UserORM Objects

```python
class UserORM(Base)
```

SQLAlchemy model representing a user.

**Attributes**:

- `username` _str | None_ - The username of the user, can be None.
- `tgid` _int_ - The Telegram ID of the user, primary key.
- `first_name` _str | None_ - The first name of the user, can be None.
- `last_name` _str | None_ - The last name of the user, can be None.
- `language_code` _str | None_ - The language code of the user, can be None.
- `is_bot` _bool_ - Indicates if the user is a bot.
- `positions` _list[PositionORM]_ - A list of positions associated with the user.

`<a id="repositories"></a>`

# repositories

`<a id="repositories.queues"></a>`

# repositories.queues

`<a id="repositories.queues.QueueRepo"></a>`

## QueueRepo Objects

```python
class QueueRepo(BaseRepo)
```

Repository class for handling queue-related database operations.

`<a id="repositories.queues.QueueRepo.get_by_chat_id"></a>`

#### get\_by\_chat\_id

```python
async def get_by_chat_id(chat_id: int) -> model | None
```

Retrieves a queue by its chat ID.

**Arguments**:

- `chat_id` - The chat ID associated with the queue.

**Returns**:

  The queue instance if found, otherwise None.

`<a id="repositories.queues.QueueRepo.get_with_positions"></a>`

#### get\_with\_positions

```python
async def get_with_positions(id: UUID) -> model | None
```

Retrieves a queue with its positions preloaded.

**Arguments**:

- `id` - The UUID of the queue.

**Returns**:

  The queue instance with positions if found, otherwise None.

`<a id="repositories.queues.QueueRepo.get_position"></a>`

#### get\_position

```python
async def get_position(queue_id: UUID, user_id: UUID) -> PositionORM | None
```

Retrieves a position in a queue for a specific user.

**Arguments**:

- `queue_id` - The UUID of the queue.
- `user_id` - The UUID of the user.

**Returns**:

  The position instance if found, otherwise None.

`<a id="repositories.queues.QueueRepo.add_position"></a>`

#### add\_position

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

`<a id="repositories.queues.QueueRepo.remove_position"></a>`

#### remove\_position

```python
async def remove_position(queue: model,
                          user_id: UUID) -> tuple[bool, int | None]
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

`<a id="repositories.queues.QueueRepo.clear"></a>`

#### clear

```python
async def clear(queue_id: UUID) -> None
```

Clears all positions from a queue.

**Arguments**:

- `queue_id` - The UUID of the queue to be cleared.

`<a id="repositories.users"></a>`

# repositories.users

`<a id="repositories.users.UserRepo"></a>`

## UserRepo Objects

```python
class UserRepo(BaseRepo)
```

Repository for managing UserORM entities.

`<a id="repositories.users.UserRepo.check_username"></a>`

#### check\_username

```python
async def check_username(value: str) -> bool
```

Checks if a username exists in the database.

**Arguments**:

- `value` - The username to check.

**Returns**:

  True if the username exists, False otherwise.

`<a id="repositories.users.UserRepo.get_by_tgid"></a>`

#### get\_by\_tgid

```python
async def get_by_tgid(tgid: int) -> model
```

Retrieves a user by their Telegram ID.

**Arguments**:

- `tgid` - The Telegram ID of the user.

**Returns**:

  The UserORM object, or None if not found.

`<a id="repositories.users.UserRepo.get_with_positions"></a>`

#### get\_with\_positions

```python
async def get_with_positions(id: UUID) -> model | None
```

Retrieves a user with their associated positions.

**Arguments**:

- `id` - The UUID of the user.

**Returns**:

  The UserORM object with positions, or None if not found.

`<a id="schemas"></a>`

# schemas

`<a id="schemas.queues"></a>`

# schemas.queues

`<a id="schemas.queues.SQueueList"></a>`

## SQueueList Objects

```python
class SQueueList(BaseModel)
```

Schema for representing a queue list.

**Attributes**:

- `id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `positions` _list[SUser] | None_ - A list of users in the queue,
  or None if not available.
- `is_new` _bool_ - Indicates if the queue is newly created.

`<a id="schemas.queues.SUserQueueCrudResponse"></a>`

## SUserQueueCrudResponse Objects

```python
class SUserQueueCrudResponse(BaseModel)
```

Schema for representing a user queue CRUD response.

**Attributes**:

- `queue_id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `user` _SUser | None_ - The user involved in the operation,
  or None if not available.

`<a id="schemas.queues.SAddUserResponse"></a>`

## SAddUserResponse Objects

```python
class SAddUserResponse(SUserQueueCrudResponse)
```

Schema for representing a response to adding a user
to a queue.

**Attributes**:

- `queue_id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `user` _SUser | None_ - The user involved in the operation,
  or None if not available.
- `position` _int_ - The position of the user in the queue.

`<a id="schemas.queues.SRemoveUserResponse"></a>`

## SRemoveUserResponse Objects

```python
class SRemoveUserResponse(SUserQueueCrudResponse)
```

Schema for representing a response to removing a user
from a queue.

**Attributes**:

- `queue_id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `user` _SUser | None_ - The user involved in the operation,
  or None if not available.
- `is_already` _bool_ - Indicates if the user was already
  not in the queue.
- `notificate_target` _int | None_ - Telegram ID of the user
  to notify, or None if no notification is needed.

`<a id="schemas.users"></a>`

# schemas.users

`<a id="schemas.users.SUser"></a>`

## SUser Objects

```python
class SUser(BaseModel)
```

Schema for representing user information.

**Attributes**:

- `id` _UUID_ - The unique identifier of the user.
- `username` _str_ - The username of the user.
- `tgid` _int_ - The Telegram ID of the user.
- `is_bot` _bool_ - Indicates if the user is a bot.
- `first_name` _str_ - The first name of the user.
- `last_name` _str | None_ - The last name of the user, if available.
- `username` _str | None_ - The username of the user, if available.
- `language_code` _str | None_ - The language code of the user, if available.

`<a id="services"></a>`

# services

`<a id="services.queues"></a>`

# services.queues

`<a id="services.queues.QueueService"></a>`

## QueueService Objects

```python
class QueueService(BaseService)
```

Service class for managing queue-related operations.

Provides methods for retrieving queue lists, adding users to queues,
removing users from queues, and clearing queues.

`<a id="services.queues.QueueService.get_queue_list"></a>`

#### get\_queue\_list

```python
async def get_queue_list(chat_id: int, from_admin: bool = False) -> SQueueList
```

Retrieves the queue list for a given chat.

**Arguments**:

- `chat_id` - The ID of the chat.
- `from_admin` - Whether the request is from an admin.

**Returns**:

- `SQueueList` - The queue list.

`<a id="services.queues.QueueService.add_user"></a>`

#### add\_user

```python
async def add_user(user: SUser, chat_id: int) -> SAddUserResponse
```

Adds a user to the queue.

**Arguments**:

- `user` - The user to add.
- `chat_id` - The ID of the chat.

**Returns**:

- `SAddUserResponse` - The response indicating the result of the
  operation.

`<a id="services.queues.QueueService.remove_user"></a>`

#### remove\_user

```python
async def remove_user(user: SUser, chat_id: int) -> SRemoveUserResponse
```

Removes a user from the queue.

**Arguments**:

- `user` - The user to remove.
- `chat_id` - The ID of the chat.

**Returns**:

- `SRemoveUserResponse` - The response indicating the result of the
  operation.

`<a id="services.queues.QueueService.clear_queue"></a>`

#### clear\_queue

```python
async def clear_queue(chat_id: int) -> UUID | None
```

Clears the queue for a given chat.

**Arguments**:

- `chat_id` - The ID of the chat.

**Returns**:

- `Optional[UUID]` - The ID of the cleared queue, or None if the queue
  does not exist.

`<a id="services.users"></a>`

# services.users

`<a id="services.users.UserService"></a>`

## UserService Objects

```python
class UserService(BaseService)
```

Service class for managing user-related operations.

Provides methods for checking usernames and updating user information.

`<a id="services.users.UserService.check_username"></a>`

#### check\_username

```python
async def check_username(value: str) -> bool
```

Checks if a username exists.

**Arguments**:

- `value` - The username to check.

**Returns**:

- `bool` - True if the username exists, False otherwise.

`<a id="services.users.UserService.update_user"></a>`

#### update\_user

```python
async def update_user(user: User) -> SUser
```

Updates or creates a user based on the provided aiogram User object.

**Arguments**:

- `user` - The aiogram User object.

**Returns**:

- `SUser` - The updated or created user as an SUser schema.

`<a id="utils"></a>`

# utils

`<a id="utils.abstract.http_client"></a>`

# utils.abstract.http\_client

`<a id="utils.abstract.http_client.HTTPClient"></a>`

## HTTPClient Objects

```python
class HTTPClient()
```

HTTP client wrapper for making requests to a specific base URL.

Encapsulates an aiohttp ClientSession and a base URL for convenient request building.

**Attributes**:

- `base_url` _HttpUrl_ - The base URL for the client.
- `session` _ClientSession_ - The aiohttp ClientSession instance.

`<a id="utils.abstract.http_client.HTTPClient.__init__"></a>`

#### \_\_init\_\_

```python
def __init__(base_url: HttpUrl, session: ClientSession) -> None
```

Initializes the HTTPClient with a base URL and ClientSession.

**Arguments**:

- `base_url` _HttpUrl_ - The base URL for the client.
- `session` _ClientSession_ - The aiohttp ClientSession instance.

`<a id="utils.abstract.repository"></a>`

# utils.abstract.repository

`<a id="utils.abstract.repository.AbstractRepository"></a>`

## AbstractRepository Objects

```python
class AbstractRepository(ABC)
```

Abstract base class for repository implementations.

Defines the interface for common data access operations.

`<a id="utils.abstract.repository.AbstractRepository.add_one"></a>`

#### add\_one

```python
@abstractmethod
async def add_one(*args: Any, **kwargs: Any) -> Any
```

Adds a single entity to the repository.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The added entity.

`<a id="utils.abstract.repository.AbstractRepository.add_n_return"></a>`

#### add\_n\_return

```python
@abstractmethod
async def add_n_return(*args: Any, **kwargs: Any) -> Any
```

Adds multiple entities to the repository and returns the result.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The result of the add operation.

`<a id="utils.abstract.repository.AbstractRepository.find_by_id"></a>`

#### find\_by\_id

```python
@abstractmethod
async def find_by_id(id: Any) -> Any | None
```

Finds an entity by its ID.

**Arguments**:

- `id` - The ID of the entity.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The found entity, or None if not found.

`<a id="utils.abstract.repository.AbstractRepository.check_existence"></a>`

#### check\_existence

```python
@abstractmethod
async def check_existence(*args: Any, **kwargs: Any) -> bool
```

Checks if an entity exists based on given criteria.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  True if the entity exists, False otherwise.

`<a id="utils.abstract.repository.AbstractRepository.merge"></a>`

#### merge

```python
@abstractmethod
async def merge(*args: Any, **kwargs: Any) -> Any
```

Merges an entity with existing data.

**Arguments**:

- `*args` - Positional arguments.
- `**kwargs` - Keyword arguments.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

**Returns**:

  The merged entity.

`<a id="utils.abstract.service"></a>`

# utils.abstract.service

`<a id="utils.abstract.service.BaseService"></a>`

## BaseService Objects

```python
class BaseService()
```

Base service class for application services.

Provides a common interface for services that require a Unit of Work.

**Attributes**:

- `uow` _ABCUnitOfWork_ - The Unit of Work instance used by the service.

`<a id="utils.abstract.service.BaseService.__init__"></a>`

#### \_\_init\_\_

```python
def __init__(uow: ABCUnitOfWork) -> None
```

Initializes the BaseService with a Unit of Work.

**Arguments**:

- `uow` _ABCUnitOfWork_ - The Unit of Work instance.

`<a id="utils.abstract.unit_of_work"></a>`

# utils.abstract.unit\_of\_work

`<a id="utils.abstract.unit_of_work.ABCUnitOfWork"></a>`

## ABCUnitOfWork Objects

```python
class ABCUnitOfWork(ABC)
```

Abstract base class for Unit of Work implementations.

Defines the interface for managing repositories and transactions.

**Attributes**:

- `users` _Type[UserRepo]_ - The repository class for user-related operations.
- `queues` _Type[QueueRepo]_ - The repository class for queue-related operations.

`<a id="utils.abstract.unit_of_work.ABCUnitOfWork.__init__"></a>`

#### \_\_init\_\_

```python
@abstractmethod
def __init__()
```

Initializes the Unit of Work.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

`<a id="utils.abstract.unit_of_work.ABCUnitOfWork.__aenter__"></a>`

#### \_\_aenter\_\_

```python
@abstractmethod
async def __aenter__()
```

Enters the asynchronous context.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

`<a id="utils.abstract.unit_of_work.ABCUnitOfWork.__aexit__"></a>`

#### \_\_aexit\_\_

```python
@abstractmethod
async def __aexit__(*args)
```

Exits the asynchronous context.

**Arguments**:

- `*args` - Arguments passed from the context manager.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

`<a id="utils.abstract.unit_of_work.ABCUnitOfWork.commit"></a>`

#### commit

```python
@abstractmethod
async def commit()
```

Commits the transaction.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

`<a id="utils.abstract.unit_of_work.ABCUnitOfWork.rollback"></a>`

#### rollback

```python
@abstractmethod
async def rollback()
```

Rolls back the transaction.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

`<a id="utils.imports"></a>`

# utils.imports

`<a id="utils.imports.load_common"></a>`

#### load\_common

```python
def load_common(package_name: str, attr_name: str,
                expected_type: type[T]) -> list[T]
```

Dynamically loads all modules in the given package and extracts common objects
with a specified attribute name.

**Arguments**:

- `package_name` _str_ - Name of the package (e.g., "bot.routers" or "app.api.v1"), use __name__.
- `attr_name` _str_ - Name of the attribute in each module (e.g., "router").
- `expected_type` _T_ - Expected type of the attribute (e.g., aiogram.Router or fastapi.APIRouter).

**Returns**:

  List of found objects matching the expected type.

`<a id="utils.mixins.singleton"></a>`

# utils.mixins.singleton

`<a id="utils.mixins.singleton.SingletonMixin"></a>`

## SingletonMixin Objects

```python
class SingletonMixin(object)
```

Mixin class that implements the Singleton pattern.

Ensures that only one instance of the class is created.

`<a id="utils.mixins.singleton.SingletonMixin.__new__"></a>`

#### \_\_new\_\_

```python
def __new__(cls)
```

Overrides the __new__ method to implement the Singleton pattern.

If an instance of the class does not exist, it creates one. Otherwise,
it returns the existing instance.

**Returns**:

  The singleton instance of the class.

`<a id="utils.mixins.sqlalchemy"></a>`

# utils.mixins.sqlalchemy

`<a id="utils.mixins.sqlalchemy.TimestampMixin"></a>`

## TimestampMixin Objects

```python
class TimestampMixin()
```

Mixin class that adds timestamp columns to SQLAlchemy models.

Provides `created_at` and `edited_at` columns for tracking record creation and modification times.

`<a id="utils.mixins.sqlalchemy.TimestampMixin.created_at"></a>`

#### created\_at

```python
@declared_attr
def created_at(cls) -> Mapped[datetime]
```

Column representing the creation timestamp.

**Returns**:

- `Mapped[datetime]` - A SQLAlchemy mapped column representing the creation timestamp.

`<a id="utils.mixins.sqlalchemy.TimestampMixin.edited_at"></a>`

#### edited\_at

```python
@declared_attr
def edited_at(cls) -> Mapped[datetime | None]
```

Column representing the last modification timestamp.

**Returns**:

  Mapped[datetime | None]: A SQLAlchemy mapped column representing the modification timestamp,
  or None if the record has not been modified.

`<a id="utils.settings"></a>`

# utils.settings

`<a id="utils.settings.Settings"></a>`

## Settings Objects

```python
class Settings(BaseSettings)
```

Application settings class.

Loads settings from environment variables and .env file.

`<a id="utils.settings.Settings.APP_NAME"></a>`

#### APP\_NAME

Name of the FastAPI application that will be displayed in places such as Swagger.

`<a id="utils.settings.Settings.DB_DBMS"></a>`

#### DB\_DBMS

Type of database management system used (e.g., sqlite, postgres).

`<a id="utils.settings.Settings.DB_NAME"></a>`

#### DB\_NAME

Name of database used.

`<a id="utils.settings.Settings.TTL_SECONDS"></a>`

#### TTL\_SECONDS

TTL cache storage time in seconds.

`<a id="utils.settings.Settings.BOT_TG_TOKEN"></a>`

#### BOT\_TG\_TOKEN

Token of the Telegram bot, which is issued by BotFather.
For more information, visit https://core.telegram.org/bots.

`<a id="utils.settings.Settings.BOT_TG_WEBHOOK"></a>`

#### BOT\_TG\_WEBHOOK

The HTTPS address of your application (WITHOUT THE REQUEST PATH) that Telegram for webhook will use.

`<a id="utils.settings.getSettings"></a>`

#### getSettings

```python
@lru_cache
def getSettings() -> Settings
```

Returns a cached instance of the application settings.

**Returns**:

- `Settings` - The application settings instance.
