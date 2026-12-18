---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.linalg.trace.html
---

# mlx.core.linalg.trace

```python
trace(a: array, /, *, offset: int = 0, dtype: Dtype | None = None, stream: StreamOrDevice = None) → array
```

Sum the diagonal along the last two axes of `a`.

This function differs from [mlx.core.trace()](mlx.core.trace.md#mlx.core.trace) in that it always
treats the last two axes as the matrix axes. [mlx.core.trace()](mlx.core.trace.md#mlx.core.trace)
uses the first two axes by default.

**Parameters:**

- **a** ([array](mlx.core.array.md#mlx.core.array)) – Input array with at least two dimensions.
- **offset** ([int](https://docs.python.org/3/builtins/functions.html#int), *optional*) – Offset from the main diagonal. Default: `0`.
- **dtype** ([Dtype](mlx.core.Dtype.md#mlx.core.Dtype), *optional*) – Data type of the sum.
- **stream** ([Stream](stream_class.md#mlx.core.Stream), *optional*) – Stream or device.

**Returns:**
: The sum of each selected diagonal.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
