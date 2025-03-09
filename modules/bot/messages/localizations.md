# `bot.messages.localization`

## `Localization` Objects

```python
class Localization()
```

Handles localization and caching for translated strings.

**Attributes**:

- `cache` _aiocache.Cache_ - cache instanse
- `TTL` _int_ - default Time-to-live for cached translations from settings
  Defaults to [`TTL_SECONDS`](settings#`TTL_SECONDS`) from env file

### `__init__`

```python
def __init__(default_lang: str = "en", ttl: int = TTL) -> None
```

Initializes the Localization instance.

**Arguments**:

- `default_lang` _str, optional_ - Default language for translations.
  Defaults to "en".
- `ttl` _int, optional_ - Time-to-live for cached translations.
  Defaults to `TTL` attribute.

### `__repr__`

```python
def __repr__() -> str
```

Returns a string representation of the Localization instance.

**Returns**:

- `str` - A formatted string containing the class name, default language, and TTL.

### `hash_kwargs`

```python
@staticmethod
def hash_kwargs(kwargs: dict) -> str:
```

Creates a SHA256 hash from the passed dictionary, previously by sorting keys and processing UUID values.

Arguments**:

- `kwargs` _dict_ -A dictionary with hashing data.

**Returns**:
	`str`: SHA-256 hash as a string.

### `get`

```python
async def get(
	key: str, 
	lang: str | None = None, 
	markup: str = "HTML", 
	**kwargs: Any
) -> str
```

Retrieves a localized string asynchronously. Uses caching to improve performance.

**Arguments**:

- `key` _str_ - The translation key.
- `lang` _str, optional_ - The language for the translation.
  Defaults to `None`, which falls back to `default_lang`.
- `markup` _str, optional_ - The format for the translation key.
  Defaults to `"HTML"`.
- `**kwargs` _Any_ - Additional parameters for formatting.

**Returns**:

- `str` - The translated string.
