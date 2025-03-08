# `models.queues`

## `QueueORM` Objects

```python
class QueueORM(Base)
```

SQLAlchemy model representing a queue.

**Attributes**:

- `chat_id` _int | None_ - The chat ID associated with the queue, can be None.
- `positions` _list\[[PositionORM](positions#PositionORM Objects)\]_- A list of positions in the queue.
