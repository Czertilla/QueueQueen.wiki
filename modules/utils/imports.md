# utils.imports

### load\_common

```python
def load_common(
	package_name: str, 
	attr_name: str, 
	expected_type: type[T]
) -> list[T]
```

Dynamically loads all modules in the given package and extracts common objects
with a specified attribute name.

**Arguments**:

- `package_name` _str_ - Name of the package (e.g., "bot.routers" or "app.api.v1"), use __name__.
- `attr_name` _str_ - Name of the attribute in each module (e.g., "router").
- `expected_type` _T_ - Expected type of the attribute (e.g., aiogram.Router or fastapi.APIRouter).

**Returns**:

  List of found objects matching the expected type.
