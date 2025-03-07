# app.config

## Settings Objects

```python
class Settings(Settings, SingletonMixin)
```

Application settings class, inheriting from [[modules/app/config#Settings Objects|Settings]] and [[singletone#SingletonMixin Objects|SingletonMixin]].

This class provides application-specific settings, including the application name
and presets for the FastAPI application. It ensures that only one instance of
the settings object is created due to the [[singletone#SingletonMixin Objects|SingletonMixin]].

**Attributes**:

- `app_name` _str_ - The name of the application, retrieved from global settings.
- `app_presets` _dict_ - A dictionary containing presets for the FastAPI application,
  including the title and lifespan context manager.