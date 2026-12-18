---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.isfinite.html
---

# mlx.core.isfinite

```python
isfinite(a: scalar | array, *, stream: StreamOrDevice = None) → array
```

Return a boolean array indicating which elements are finite.

An element is finite if it is not infinite or NaN.

**Parameters:**
: **a** ([array](mlx.core.array.md#mlx.core.array) *or* *scalar*) – Input array or scalar.

**Returns:**
: The boolean array indicating which elements are finite.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
