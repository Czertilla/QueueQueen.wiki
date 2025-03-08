# `loggers.config`

## `ColorizedFormatter` Objects

```python
class ColorizedFormatter(logging.Formatter)
```

Formatter for colorized log messages

### `format`

```python
def format(record: logging.LogRecord) -> str
```

Formats the log record with color based on the log level

## `JSONFormatter` Objects

```python
class JSONFormatter(logging.Formatter)
```

Formatter for JSONL logs

### `format`

```python
def format(record: logging.LogRecord) -> str
```

Formats the log record as a JSON string.

### `setup`

```python
def setup()
```

Loads the logging configuration and creates necessary directories