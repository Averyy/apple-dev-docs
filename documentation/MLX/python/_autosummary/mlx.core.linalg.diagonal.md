---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.linalg.diagonal.html
---

# mlx.core.linalg.diagonal

```python
diagonal(a: array, /, *, offset: int = 0, stream: StreamOrDevice = None) → array
```

Extract the diagonal along the last two axes of `a`.

This function differs from [mlx.core.diagonal()](mlx.core.diagonal.md#mlx.core.diagonal) in that it always
treats the last two axes as the matrix axes. [mlx.core.diagonal()](mlx.core.diagonal.md#mlx.core.diagonal)
uses the first two axes by default.

**Parameters:**

- **a** ([array](mlx.core.array.md#mlx.core.array)) – Input array with at least two dimensions.
- **offset** ([int](https://docs.python.org/3/builtins/functions.html#int), *optional*) – Offset from the main diagonal. Default: `0`.
- **stream** ([Stream](stream_class.md#mlx.core.Stream), *optional*) – Stream or device.

**Returns:**
: The selected diagonals along the last axis.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
