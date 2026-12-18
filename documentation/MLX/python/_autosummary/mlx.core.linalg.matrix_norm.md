---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.linalg.matrix_norm.html
---

# mlx.core.linalg.matrix_norm

```python
matrix_norm(x: array, /, *, keepdims: bool = False, ord: int | float | str = 'fro', stream: StreamOrDevice = None) → array
```

Computes the matrix norm over the last two axes.

**Parameters:**

- **x** ([array](mlx.core.array.md#mlx.core.array)) – Input array with at least two dimensions.
- **keepdims** ([bool](https://docs.python.org/3/builtins/functions.html#bool), *optional*) – If `True`, the normed axes are left in
the result as dimensions with size one. Default: `False`.
- **ord** ([int](https://docs.python.org/3/builtins/functions.html#int), [float](https://docs.python.org/3/builtins/functions.html#float) *or* [str](https://docs.python.org/3/builtins/stdtypes.html#str), *optional*) – Order of the norm. Default: `"fro"`.
The orders `2`, `-2` and `"nuc"` use SVD and require a CPU
stream.
- **stream** ([Stream](stream_class.md#mlx.core.Stream), *optional*) – Stream or device. Defaults to `None`
in which case the default stream of the default device is used.

**Returns:**
: The matrix norm(s).

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
