---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.signbit.html
---

# mlx.core.signbit

```python
signbit(a: array | bool | int | float, /, *, stream: StreamOrDevice = None) → array
```

Test whether the sign bit is set for each element.

Negative zero and NaNs with a set sign bit return `True`.
Unsigned integers and booleans return `False`.

**Parameters:**
: **a** ([array](mlx.core.array.md#mlx.core.array) *or* [bool](https://docs.python.org/3/builtins/functions.html#bool) *or* [int](https://docs.python.org/3/builtins/functions.html#int) *or* [float](https://docs.python.org/3/builtins/functions.html#float)) – Input array or scalar with a non-complex dtype.

**Returns:**
: A boolean array with the same shape as `a`,
containing `True` where the sign bit is set and `False`
otherwise.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
