# app.config

## `Settings` Objects

```python
class Settings(Settings, SingletonMixin)
```

Application settings class, inheriting from [`Settings`](modules/app/config#Settings Objects) and [`SingletonMixin`](singletone#SingletonMixin_Objects).

This class provides application-specific settings, including the application name
and presets for the [FastAPI](https://fastapi.tiangolo.com/) application. It ensures that only one instance of
the settings object is created due to the [`SingletonMixin`](singletone#SingletonMixin_Objects).

**Attributes**:

- `app_name` _str_ - The name of the application, retrieved from global settings.
- `app_presets` _dict_ - A dictionary containing presets for the [FastAPI](https://fastapi.tiangolo.com/) application,
  including the title and lifespan context manager.