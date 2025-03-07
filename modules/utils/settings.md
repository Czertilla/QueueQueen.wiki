# utils.settings

## Settings Objects

```python
class Settings(BaseSettings)
```

Application settings class.

Loads settings from environment variables and .env file.

### APP\_NAME

`str`: Name of the FastAPI application that will be displayed in places such as Swagger.

### DB\_DBMS

`str`: Type of database management system used (e.g., `sqlite`, `postgres`).

### DB\_NAME

`str`: Name of database used.

### TTL\_SECONDS

`int`: TTL cache storage time in seconds.

### BOT\_TG\_TOKEN

`str`: Token of the Telegram bot, which is issued by BotFather.
For more information, visit https://core.telegram.org/bots.

### BOT\_TG\_WEBHOOK

`url`: The HTTPS address of your application (WITHOUT THE REQUEST PATH) that Telegram for webhook will use.

### BOT\_PARSE\_MOD
`str`: Parse mode for bot messages (can be: HTML, MARKDOWN, MARKDOWNV2)

### getSettings

```python
@lru_cache
def getSettings() -> Settings
```

Returns a cached instance of the application settings.

**Returns**:

- `Settings` - The application settings instance.
