---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.expm1.html
---

# mlx.core.expm1

```python
expm1(a: array | bool | int | float, /, *, stream: StreamOrDevice = None) → array
```

Element-wise exponential minus 1.

Computes `exp(x) - 1` with greater precision for small `x`.

**Parameters:**
: **a** ([array](mlx.core.array.md#mlx.core.array) *or* [bool](https://docs.python.org/3/builtins/functions.html#bool) *or* [int](https://docs.python.org/3/builtins/functions.html#int) *or* [float](https://docs.python.org/3/builtins/functions.html#float)) – Input array or scalar with a non-complex dtype.

**Returns:**
: The expm1 of `a`.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
