Welcome to the QueueQueen wiki!

# main

# api

# api.dependencies

# api.routers


# app

# app.app

# app.config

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

# app.contextmanager


### startup

```python
async def startup(app: FastAPI)
```

Asynchronous startup function for the FastAPI application.

This function performs initialization tasks such as setting the Telegram bot webhook,
configuring allowed updates, and potentially initializing a cache (commented out in the code).

**Arguments**:

- `app` _FastAPI_ - The FastAPI application instance.

### shutdown

```python
async def shutdown(app: FastAPI)
```

Asynchronous shutdown function for the FastAPI application.

This function performs cleanup tasks such as deleting the Telegram bot webhook.

**Arguments**:

- `app` _FastAPI_ - The FastAPI application instance.

### lifespan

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

# bot

# bot.bot

# bot.messages.localization

## Localization Objects

```python
class Localization()
```

Handles localization and caching for translated strings.

**Attributes**:

- `cache` _aiocache.Cache_ - cache instanse
- `TTL` _int_ - default Time-to-live for cached translations from settings
  Defaults to `TTL_SECONDS` from settings

### \_\_init\_\_

```python
def __init__(default_lang: str = "en", ttl: int = TTL) -> None
```

Initializes the Localization instance.

**Arguments**:

- `default_lang` _str, optional_ - Default language for translations.
  Defaults to "en".
- `ttl` _int, optional_ - Time-to-live for cached translations.
  Defaults to `TTL` attribute.

### \_\_repr\_\_

```python
def __repr__() -> str
```

Returns a string representation of the Localization instance.

**Returns**:

- `str` - A formatted string containing the class name, default language, and TTL.

### get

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
  Defaults to `DEFAULT_MARKUP`.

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

- `queue_list` _SQueueList_ - The queue list data.

**Returns**:

- `str` - The formatted queue list message.

### on\_add\_user

```python
async def on_add_user(response: SAddUserResponse) -> str
```

Constructs a message for adding a user to the queue.

**Arguments**:

- `response` _SAddUserResponse_ - The response containing user addition
  details.

**Returns**:

- `str` - The localized message.

### on\_remove\_user

```python
async def on_remove_user(response: SRemoveUserResponse) -> str
```

Constructs a message for removing a user from the queue.

**Arguments**:

- `response` _SRemoveUserResponse_ - The response containing user removal
  details.

**Returns**:

- `str` - The localized message.

### on\_user\_queue\_crud

```python
async def on_user_queue_crud(response: SUserQueueCrudResponse) -> str
```

Constructs a message based on a CRUD operation performed on the queue.

**Arguments**:

- `response` _SUserQueueCrudResponse_ - The response containing queue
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

# bot.routers.commands

### start

```python
@router.message(CommandStart())
async def start(message: Message) -> None
```

Handles the /start command.

Updates user information, checks if the user is an admin, and sends a response
based on the user's permissions.

**Arguments**:

- `message` _Message_ - The incoming Message object.

### join

```python
@router.message(Command("join"))
async def join(message: Message) -> None
```

Handles the /join command.

Adds the user to the queue and sends a response with the result.

**Arguments**:

- `message` _Message_ - The incoming Message object.

### quit

```python
@router.message(Command("quit"))
async def quit(message: Message, bot: Bot) -> None
```

Handles the /quit command.

Removes the user from the queue, notifies the next user in line, and sends a response.

**Arguments**:

- `message` _Message_ - The incoming Message object.
- `bot` _Bot_ - The Bot instance.

### check

```python
@router.message(Command("check"))
async def check(message: Message) -> None
```

Handles the /check command.

Retrieves and sends the current queue list.

**Arguments**:

- `message` _Message_ - The incoming Message object.

### clear

```python
@router.message(Command("clear"))
async def clear(message: Message) -> None
```

Handles the /clear command.

Checks if the user is an admin and clears the queue if they are.

**Arguments**:

- `message` _Message_ - The incoming Message object.

# bot.routers

# database

# database.sqlalchemy.base

## IdMixin Objects

```python
class IdMixin()
```

Mixin class that provides a UUID primary key for database models.

### id

```python
@declared_attr
def id(cls) -> Mapped[UUID]
```

Defines the primary key field as a UUID.

**Returns**:

- `Mapped[UUID]` - A mapped column with a UUID primary key.

## Base Objects

```python
class Base(DeclarativeBase, IdMixin)
```

Abstract base class for SQLAlchemy models, including default type mappings.

**Attributes**:

- `type_annotation_map` _dict_ - Maps Python types to SQLAlchemy types.

## SQLAlchemyRepository Objects

```python
class SQLAlchemyRepository(AbstractRepository)
```

Asynchronous repository for performing database operations using SQLAlchemy.

**Attributes**:

- `model` _type[Base]_ - The SQLAlchemy model class.
- `logger` _Logger_ - Logger instance for logging SQL operations.

### \_\_new\_\_

```python
def __new__(cls, *args: Any, **kwargs: Any) -> "SQLAlchemyRepository"
```

Creates a new repository instance and initializes the logger.

**Returns**:

- `SQLAlchemyRepository` - A new repository instance.

### \_\_init\_\_

```python
def __init__(session: AsyncSession) -> None
```

Initializes the repository with an async SQLAlchemy session.

**Arguments**:

- `session` _AsyncSession_ - The SQLAlchemy async session instance.

### execute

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

### flush

```python
async def flush() -> None
```

Flushes the current session, synchronizing it with the database.

### get

```python
async def get(id: UUID) -> model | None
```

Retrieves a model instance by its primary key.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

  model | None: The instance if found, otherwise None.

### get\_with\_options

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

### merge

```python
async def merge(data_orm: model, flush: bool = False) -> None
```

Merges an instance into the session.

**Arguments**:

- `data_orm` _model_ - The ORM instance to merge.
- `flush` _bool, optional_ - Whether to flush the session after merging.
  Defaults to False.

### add\_one

```python
async def add_one(data: dict[str, Any]) -> UUID
```

Inserts a new instance into the database and returns its primary key.

**Arguments**:

- `data` _dict[str, Any]_ - The data dictionary for the new instance.

**Returns**:

- `UUID` - The primary key of the created instance.

### add\_n\_return

```python
async def add_n_return(data: dict[str, Any], options: tuple = ()) -> model
```

Inserts a new instance and returns the full model instance.

**Arguments**:

- `data` _dict[str, Any]_ - The data dictionary for the new instance.
- `options` _tuple, optional_ - SQLAlchemy query options. Defaults to ().

**Returns**:

- `model` - The created instance.

### update

```python
async def update(data: dict[str, Any], id: UUID) -> Result
```

Updates an existing instance in the database.

**Arguments**:

- `data` _dict[str, Any]_ - The updated data.
- `id` _UUID_ - The primary key of the instance to update.

**Returns**:

- `Result` - The execution result.

### find\_by\_id

```python
async def find_by_id(id: UUID) -> model | None
```

Finds an instance by its primary key.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

  model | None: The instance if found, otherwise None.

### find\_all

```python
async def find_all(**filters: Any) -> list[model]
```

Finds all instances that match the given filters.

**Arguments**:

- `**filters` _Any_ - Key-value pairs used to filter results.

**Returns**:

- `list[model]` - A list of matching instances.

### check\_existence

```python
async def check_existence(id: UUID) -> bool
```

Checks if an instance with the given primary key exists.

**Arguments**:

- `id` _UUID_ - The primary key of the instance.

**Returns**:

- `bool` - True if the instance exists, otherwise False.

### delete

```python
async def delete(id: UUID) -> None
```

Deletes an instance from the database.

**Arguments**:

- `id` _UUID_ - The primary key of the instance to delete.

# database.sqlalchemy.pgsql

# database.sqlalchemy.sqlite

# database.sqlalchemy

# loggers

# loggers.config

## ColorizedFormatter Objects

```python
class ColorizedFormatter(logging.Formatter)
```

Formatter for colorized log messages

### format

```python
def format(record: logging.LogRecord) -> str
```

Formats the log record with color based on the log level

## JSONFormatter Objects

```python
class JSONFormatter(logging.Formatter)
```

Formatter for JSONL logs

### format

```python
def format(record: logging.LogRecord) -> str
```

Formats the log record as a JSON string.

### setup

```python
def setup()
```

Loads the logging configuration and creates necessary directories

# loggers.formats

# loggers.handlers

## GzipTimedRotatingFileHandler Objects

```python
class GzipTimedRotatingFileHandler(TimedRotatingFileHandler)
```

Timed rotating file handler with automatic gzip compression.

### doRollover

```python
def doRollover()
```

Compresses the rotated log file using gzip.

# models

# models.positions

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

# models.queues

## QueueORM Objects

```python
class QueueORM(Base)
```

SQLAlchemy model representing a queue.

**Attributes**:

- `chat_id` _int | None_ - The chat ID associated with the queue, can be None.
- `positions` _list[PositionORM]_ - A list of positions in the queue.

# models.users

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

# repositories

# repositories.queues

## QueueRepo Objects

```python
class QueueRepo(BaseRepo)
```

Repository class for handling queue-related database operations.

### get\_by\_chat\_id

```python
async def get_by_chat_id(chat_id: int) -> model | None
```

Retrieves a queue by its chat ID.

**Arguments**:

- `chat_id` - The chat ID associated with the queue.

**Returns**:

  The queue instance if found, otherwise None.

### get\_with\_positions

```python
async def get_with_positions(id: UUID) -> model | None
```

Retrieves a queue with its positions preloaded.

**Arguments**:

- `id` - The UUID of the queue.

**Returns**:

  The queue instance with positions if found, otherwise None.

### get\_position

```python
async def get_position(queue_id: UUID, user_id: UUID) -> PositionORM | None
```

Retrieves a position in a queue for a specific user.

**Arguments**:

- `queue_id` - The UUID of the queue.
- `user_id` - The UUID of the user.

**Returns**:

  The position instance if found, otherwise None.

### add\_position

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

### remove\_position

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

### clear

```python
async def clear(queue_id: UUID) -> None
```

Clears all positions from a queue.

**Arguments**:

- `queue_id` - The UUID of the queue to be cleared.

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

# schemas

# schemas.queues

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

# schemas.users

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

# services

# services.queues

## QueueService Objects

```python
class QueueService(BaseService)
```

Service class for managing queue-related operations.

Provides methods for retrieving queue lists, adding users to queues,
removing users from queues, and clearing queues.

### get\_queue\_list

```python
async def get_queue_list(chat_id: int, from_admin: bool = False) -> SQueueList
```

Retrieves the queue list for a given chat.

**Arguments**:

- `chat_id` - The ID of the chat.
- `from_admin` - Whether the request is from an admin.

**Returns**:

- `SQueueList` - The queue list.

### add\_user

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

### remove\_user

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

# services.users

## UserService Objects

```python
class UserService(BaseService)
```

Service class for managing user-related operations.

Provides methods for checking usernames and updating user information.

### check\_username

```python
async def check_username(value: str) -> bool
```

Checks if a username exists.

**Arguments**:

- `value` - The username to check.

**Returns**:

- `bool` - True if the username exists, False otherwise.

### update\_user

```python
async def update_user(user: User) -> SUser
```

Updates or creates a user based on the provided aiogram User object.

**Arguments**:

- `user` - The aiogram User object.

**Returns**:

- `SUser` - The updated or created user as an SUser schema.

# utils

# utils.abstract.http\_client

## HTTPClient Objects

```python
class HTTPClient()
```

HTTP client wrapper for making requests to a specific base URL.

Encapsulates an aiohttp ClientSession and a base URL for convenient request building.

**Attributes**:

- `base_url` _HttpUrl_ - The base URL for the client.
- `session` _ClientSession_ - The aiohttp ClientSession instance.

### \_\_init\_\_

```python
def __init__(base_url: HttpUrl, session: ClientSession) -> None
```

Initializes the HTTPClient with a base URL and ClientSession.

**Arguments**:

- `base_url` _HttpUrl_ - The base URL for the client.
- `session` _ClientSession_ - The aiohttp ClientSession instance.

# utils.abstract.repository

## AbstractRepository Objects

```python
class AbstractRepository(ABC)
```

Abstract base class for repository implementations.

Defines the interface for common data access operations.

### add\_one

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

### add\_n\_return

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

### find\_by\_id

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

### check\_existence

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

### merge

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

# utils.abstract.service

## BaseService Objects

```python
class BaseService()
```

Base service class for application services.

Provides a common interface for services that require a Unit of Work.

**Attributes**:

- `uow` _ABCUnitOfWork_ - The Unit of Work instance used by the service.

### \_\_init\_\_

```python
def __init__(uow: ABCUnitOfWork) -> None
```

Initializes the BaseService with a Unit of Work.

**Arguments**:

- `uow` _ABCUnitOfWork_ - The Unit of Work instance.

# utils.abstract.unit\_of\_work

## ABCUnitOfWork Objects

```python
class ABCUnitOfWork(ABC)
```

Abstract base class for Unit of Work implementations.

Defines the interface for managing repositories and transactions.

**Attributes**:

- `users` _Type[UserRepo]_ - The repository class for user-related operations.
- `queues` _Type[QueueRepo]_ - The repository class for queue-related operations.

### \_\_init\_\_

```python
@abstractmethod
def __init__()
```

Initializes the Unit of Work.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### \_\_aenter\_\_

```python
@abstractmethod
async def __aenter__()
```

Enters the asynchronous context.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### \_\_aexit\_\_

```python
@abstractmethod
async def __aexit__(*args)
```

Exits the asynchronous context.

**Arguments**:

- `*args` - Arguments passed from the context manager.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### commit

```python
@abstractmethod
async def commit()
```

Commits the transaction.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

### rollback

```python
@abstractmethod
async def rollback()
```

Rolls back the transaction.

**Raises**:

- `NotImplementedError` - If the method is not implemented in a subclass.

# utils.imports

### load\_common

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

# utils.mixins.singleton

## SingletonMixin Objects

```python
class SingletonMixin(object)
```

Mixin class that implements the Singleton pattern.

Ensures that only one instance of the class is created.

### \_\_new\_\_

```python
def __new__(cls)
```

Overrides the __new__ method to implement the Singleton pattern.

If an instance of the class does not exist, it creates one. Otherwise,
it returns the existing instance.

**Returns**:

  The singleton instance of the class.

# utils.mixins.sqlalchemy

## TimestampMixin Objects

```python
class TimestampMixin()
```

Mixin class that adds timestamp columns to SQLAlchemy models.

Provides `created_at` and `edited_at` columns for tracking record creation and modification times.

### created\_at

```python
@declared_attr
def created_at(cls) -> Mapped[datetime]
```

Column representing the creation timestamp.

**Returns**:

- `Mapped[datetime]` - A SQLAlchemy mapped column representing the creation timestamp.

### edited\_at

```python
@declared_attr
def edited_at(cls) -> Mapped[datetime | None]
```

Column representing the last modification timestamp.

**Returns**:

  Mapped[datetime | None]: A SQLAlchemy mapped column representing the modification timestamp,
  or None if the record has not been modified.

# utils.settings

## Settings Objects

```python
class Settings(BaseSettings)
```

Application settings class.

Loads settings from environment variables and .env file.

### APP\_NAME

Name of the FastAPI application that will be displayed in places such as Swagger.

### DB\_DBMS

Type of database management system used (e.g., sqlite, postgres).

### DB\_NAME

Name of database used.

### TTL\_SECONDS

TTL cache storage time in seconds.

### BOT\_TG\_TOKEN

Token of the Telegram bot, which is issued by BotFather.
For more information, visit https://core.telegram.org/bots.

### BOT\_TG\_WEBHOOK

The HTTPS address of your application (WITHOUT THE REQUEST PATH) that Telegram for webhook will use.

### getSettings

```python
@lru_cache
def getSettings() -> Settings
```

Returns a cached instance of the application settings.

**Returns**:

- `Settings` - The application settings instance.
