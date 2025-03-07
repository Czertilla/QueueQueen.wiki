# utils.mixins.singleton

## SingletonMixin Objects

```python
class SingletonMixin(object)
```

Mixin class that implements the Singleton pattern.

Ensures that only one instance of the class is created.

### \_\_new\_\_

```python
def __new__(cls)
```

Overrides the __new__ method to implement the Singleton pattern.

If an instance of the class does not exist, it creates one. Otherwise,
it returns the existing instance.

**Returns**:

  The singleton instance of the class.
