# schemas.queues

## `SQueueList` Objects

```python
class SQueueList(BaseModel)
```

Schema for representing a queue list.

**Attributes**:

- `id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `positions` _list[SUser] | None_ - A list of users in the queue,
  or None if not available.
- `is_new` _bool_ - Indicates if the queue is newly created.

## `SUserQueueCrudResponse` Objects

```python
class SUserQueueCrudResponse(BaseModel)
```

Schema for representing a user queue CRUD response.

**Attributes**:

- `queue_id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `user` _SUser | None_ - The user involved in the operation,
  or None if not available.
- `is_already` _bool_ - Indicates if the user was already
  (not) in the queue.

## `SAddUserResponse` Objects

```python
class SAddUserResponse(SUserQueueCrudResponse)
```

Schema for representing a response to adding a user to a queue.

**Attributes**:

- `queue_id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `user` _[SUser](schemas/users#`SUser`_Objects) | None_ - The user involved in the operation,
  or None if not available.
- `is_already` _bool_ - Indicates if the user was already
  in the queue.
- `position` _int_ - The position of the user in the queue.

## `SRemoveUserResponse` Objects

```python
class SRemoveUserResponse(SUserQueueCrudResponse)
```

Schema for representing a response to removing a user from a queue.

**Attributes**:

- `queue_id` _UUID | None_ - The unique identifier of the queue,
  or None if not available.
- `user` _[SUser](schemas/users#`SUser`_Objects) | None_ - The user involved in the operation,
  or None if not available.
- `is_already` _bool_ - Indicates if the user was already
  not in the queue.
- `notificate_target` _int | None_ - Telegram ID of the user
  to notify, or None if no notification is needed.
