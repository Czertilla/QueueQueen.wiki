# `models.users`

## `UserORM` Objects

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
- `positions` _list\[[PositionORM](positions#`PositionORM`_Objects)\]_ - A list of positions associated with the user.