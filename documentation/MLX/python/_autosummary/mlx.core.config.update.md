---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.config.update.html
---

# mlx.core.config.update

```python
update(name: str, value: int) → None
```

Set the value of a process-wide configuration.

The configurations already accessed in threads other than the calling
thread will not be updated by this API, but new threads created after
the call will get the updated values.

See [Environment Variables](../../usage/environment_variables.md#environment-variables) for available configurations.

**Parameters:**

- **name** ([str](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of configuration.
- **value** ([int](https://docs.python.org/3/builtins/functions.html#int)) – Value of configuration.
