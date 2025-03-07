# api.routers.webhook

FastAPI router for handling Telegram webhook updates.

This module defines an API router for processing incoming Telegram
updates via a webhook. It integrates with aiogram's dispatcher to
handle updates efficiently.

Routes:

- `POST` /webhook: Processes incoming Telegram updates.

Dependencies:

- [aiogram](https://github.com/aiogram/aiogram) for handling Telegram bot updates.
- [FastAPI](https://github.com/fastapi/fastapi) for defining the webhook endpoint.

## Usage

This router should be included in the main FastAPI application
and exposed as the webhook URL for the Telegram bot.

In this project, this happens automatically using the [load_commons](imports#load _common) function

## Module Contents

### `router`

```python
router = APIRouter(prefix="/webhook", tags=["webhook"])
```

Defines a FastAPI router for handling Telegram webhook requests.

### `webhook`

```python
@router.post("")
async def webhook(request: Request) -> None
```

Handles incoming Telegram updates via webhook.

Validates the request JSON as an aiogram Update model and feeds it
to the aiogram Dispatcher.

**Arguments**:

- `request` - The FastAPI Request object containing the update data.
