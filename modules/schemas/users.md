# schemas.users

## `SUser` Objects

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