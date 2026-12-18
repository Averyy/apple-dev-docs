---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.erf.html
---

# mlx.core.erf

```python
erf(a: array | bool | int | float, /, *, stream: StreamOrDevice = None) → array
```

Element-wise error function.

\[\mathrm{erf}(x) = \frac{2}{\sqrt{\pi}} \int_0^x e^{-t^2} \, dt\]

**Parameters:**
: **a** ([array](mlx.core.array.md#mlx.core.array) *or* [bool](https://docs.python.org/3/builtins/functions.html#bool) *or* [int](https://docs.python.org/3/builtins/functions.html#int) *or* [float](https://docs.python.org/3/builtins/functions.html#float)) – Input array or scalar with a non-complex dtype.

**Returns:**
: The error function of `a`.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
