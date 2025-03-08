# `models`

## Overview

The `models` package contains all the ORM models for working with the database and migrations. It is important to remember that [alembic](https://alembic.sqlalchemy.org/en/latest/index.html) is configured to scan this particular package.

## Package Structure
- [src/](Modules)models/ - package, contains ORM models
    - [[positions]] - model for positions
    - [queues](modules/models/queues) - queue-related models
    - [users](modules/models/users) - user-related models

## Best Practices

To add new table and ORM Model, use this template
```python
from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, Optional
  
from models.positions import PositionORM
  
  
class _Your_ORM(Base):
    __tablename__ = "_your_table"

```

### Timestamps

You can use [`TimestampMixin`](modules/utils/mixins/sqlalchemy#`TimestampMixin`_Objects) to add timestamp columns to your model, like this
```python
from database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, Optional

from utils.mixins.sqlalchemy import TimestampMixin

from models.positions import PositionORM
  
  
class _Your_ORM(Base, TimestampMixin):
    __tablename__ = "_your_table"

```