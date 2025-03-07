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