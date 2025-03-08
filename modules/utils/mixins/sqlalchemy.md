# utils.mixins.sqlalchemy

## `TimestampMixin` Objects

```python
class TimestampMixin()
```

Mixin class that adds timestamp columns to SQLAlchemy models.

Provides `created_at` and `edited_at` columns for tracking record creation and modification times.

### `created_at`

```python
@declared_attr
def created_at(cls) -> Mapped[datetime]
```

Column representing the creation timestamp.

**Returns**:

- `Mapped[datetime]` - A SQLAlchemy mapped column representing the creation timestamp.

### `edited_at`

```python
@declared_attr
def edited_at(cls) -> Mapped[datetime | None]
```

Column representing the last modification timestamp.

**Returns**:

  `Mapped[datetime | None]`: A SQLAlchemy mapped column representing the modification timestamp, or `None` if the record has not been modified.
