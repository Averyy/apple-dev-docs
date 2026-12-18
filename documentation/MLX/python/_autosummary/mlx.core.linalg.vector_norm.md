---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.linalg.vector_norm.html
---

# mlx.core.linalg.vector_norm

```python
vector_norm(x: array, /, *, axis: None | int | list[int] = None, keepdims: bool = False, ord: int | float = 2, stream: StreamOrDevice = None) → array
```

Computes the vector norm of an array.

**Parameters:**

- **x** ([array](mlx.core.array.md#mlx.core.array)) – Input array.
- **axis** ([int](https://docs.python.org/3/builtins/functions.html#int) *or* [list](https://docs.python.org/3/builtins/stdtypes.html#list)[[int](https://docs.python.org/3/builtins/functions.html#int)], *optional*) – Axis or axes along which to
compute vector norms. If `None`, the vector norm is computed over
all array values. Default: `None`.
- **keepdims** ([bool](https://docs.python.org/3/builtins/functions.html#bool), *optional*) – If `True`, the normed axes are left in
the result as dimensions with size one. Default: `False`.
- **ord** ([int](https://docs.python.org/3/builtins/functions.html#int) *or* [float](https://docs.python.org/3/builtins/functions.html#float), *optional*) – Order of the norm. Default: `2`.
- **stream** ([Stream](stream_class.md#mlx.core.Stream), *optional*) – Stream or device. Defaults to `None`
in which case the default stream of the default device is used.

**Returns:**
: The vector norm(s).

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
