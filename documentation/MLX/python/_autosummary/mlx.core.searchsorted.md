---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.searchsorted.html
---

# mlx.core.searchsorted

```python
searchsorted(sorted_sequence: array, values: scalar | array, /, side: str = 'left', sorter: array | None = None, *, stream: StreamOrDevice = None) → array
```

Find the indices that keep `sorted_sequence` sorted when inserting `values`.

**Parameters:**

- **sorted_sequence** ([array](mlx.core.array.md#mlx.core.array)) – A 1-D array sorted in ascending order, or
an unsorted 1-D array when `sorter` is provided.
- **values** (*scalar* *or* [array](mlx.core.array.md#mlx.core.array)) – The values to insert. May be a scalar or
an array of any shape.
- **side** ([str](https://docs.python.org/3/builtins/stdtypes.html#str), *optional*) – Either `'left'` or `'right'`. With
`'left'` the first suitable index is returned, so the result is
the number of elements strictly less than the value. With
`'right'` the last is returned, so the result is the number of
elements less than or equal to it. The two differ only where a
value is already present. Default: `'left'`.
- **sorter** ([array](mlx.core.array.md#mlx.core.array), *optional*) – A 1-D integer array of indices that sort
`sorted_sequence` in ascending order. Out-of-range indices
result in undefined behavior. Default: `None`.

**Returns:**
: A `uint32` array with the same shape as `values`, holding
indices in `[0, sorted_sequence.size]`.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)

Example

```
>>> a = mx.array([1, 2, 2, 4])
>>> mx.searchsorted(a, mx.array([0, 2, 3, 5]))
array([0, 1, 3, 4], dtype=uint32)
>>> mx.searchsorted(a, mx.array([0, 2, 3, 5]), side="right")
array([0, 3, 3, 4], dtype=uint32)
```
