# `loggers.handlers`

## `GzipTimedRotatingFileHandler` Objects

```python
class GzipTimedRotatingFileHandler(TimedRotatingFileHandler)
```

Timed rotating file handler with automatic gzip compression.

### `doRollover`

```python
def doRollover()
```

Compresses the rotated log file using gzip.
