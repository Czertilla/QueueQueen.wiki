# `models.positions`

## `PositionORM` Objects

```python
class PositionORM(Base, TimestampMixin)
```

SQLAlchemy model representing a position in a queue.

**Attributes**:

- `user_id` _UUID_ - The UUID of the user, foreign key referencing users.id.
- `queue_id` _UUID_ - The UUID of the queue, foreign key referencing queues.id.
- `user` _[UserORM](modules/models/users#`UserORM`_Objects)_ - The user associated with the position.
- `queue` _[QueueORM](modules/models/queues#`QueueORM`_Objects)_ - The queue associated with the position.
- `position` _int | None_ - The position number in the queue, can be None.