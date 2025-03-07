# models.queues

## QueueORM Objects

```python
class QueueORM(Base)
```

SQLAlchemy model representing a queue.

**Attributes**:

- `chat_id` _int | None_ - The chat ID associated with the queue, can be None.
- `positions` _list[[positions#PositionORM Objects|PositionORM]]_ - A list of positions in the queue.
