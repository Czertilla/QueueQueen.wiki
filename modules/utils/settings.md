# utils.settings

## `Settings` Objects

```python
class Settings(BaseSettings)
```

Application settings class.

Loads settings from environment variables and .env file.

### `APP_NAME`

`str`: Name of the FastAPI application that will be displayed in places such as Swagger.

### `DB_DBMS`

`str`: Type of database management system used (e.g., `sqlite`, `postgres`).

### `DB_NAME`

`str`: Name of database used.

### `DB_USER`

   `str`: Username for connecting to the database (required for PostgreSQL).

### `DB_PASS`

`str`: Password for the database user (required for PostgreSQL).

### `DB_HOST`

`str`: Hostname or IP address of the database server (required for PostgreSQL).

DB_PORT: str | None = None

`str`: Port number on which the database server is running (required for PostgreSQL).

### `TTL_SECONDS`

`int`: TTL cache storage time in seconds.

### `BOT_TG_TOKEN`

`str`: Token of the Telegram bot, which is issued by BotFather.
For more information, visit https://core.telegram.org/bots.

### `BOT_TG_WEBHOOK`

`url`: The HTTPS address of your application (WITHOUT THE REQUEST PATH) that Telegram for webhook will use.

### `BOT_PARSE_MOD`
`str`: Parse mode for bot messages (can be: `HTML`, `MARKDOWN`, `MARKDOWNV2`)

### `check_postgres_fields`

```python
def check_postgres_fields(
	cls, value: str | None, info: ValidationInfo
) -> str | None:
```

Ensures that PostgreSQL-related fields are set when DB_DBMS is `postgres`.

**Raises**:

- `ValueError`: If a required PostgreSQL field is missing.
___

## `getSettings`

```python
@lru_cache
def getSettings() -> Settings
```

Returns a cached instance of the application settings.

**Returns**:

- `Settings` - The application settings instance.
