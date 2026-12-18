---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.sigmoid.html
---

# mlx.core.sigmoid

```python
sigmoid(a: array | bool | int | float, /, *, stream: StreamOrDevice = None) → array
```

Element-wise logistic sigmoid.

The logistic sigmoid function is:

\[\mathrm{sigmoid}(x) = \frac{1}{1 + e^{-x}}\]

**Parameters:**
: **a** ([array](mlx.core.array.md#mlx.core.array) *or* [bool](https://docs.python.org/3/builtins/functions.html#bool) *or* [int](https://docs.python.org/3/builtins/functions.html#int) *or* [float](https://docs.python.org/3/builtins/functions.html#float)) – Input array or scalar with a non-complex dtype.

**Returns:**
: The logistic sigmoid of `a`.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
