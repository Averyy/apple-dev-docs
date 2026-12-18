---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.moveaxis.html
---

# mlx.core.moveaxis

```python
moveaxis(a: array, /, source: int | Sequence[int], destination: int | Sequence[int], *, stream: StreamOrDevice = None) → array
```

Move axes of an array to new positions.

**Parameters:**

- **a** ([array](mlx.core.array.md#mlx.core.array)) – Input array.
- **source** ([int](https://docs.python.org/3/builtins/functions.html#int) *or* *Sequence*[[int](https://docs.python.org/3/builtins/functions.html#int)]) – Original positions of the axes to move.
- **destination** ([int](https://docs.python.org/3/builtins/functions.html#int) *or* *Sequence*[[int](https://docs.python.org/3/builtins/functions.html#int)]) – Destination positions for each of the original axes.

**Returns:**
: The array with moved axes.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
