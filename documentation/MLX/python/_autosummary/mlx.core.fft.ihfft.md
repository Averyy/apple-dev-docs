---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.fft.ihfft.html
---

# mlx.core.fft.ihfft

```python
ihfft(a: array, n: int | None = None, axis: int = -1, norm: str = 'backward', stream: Stream | ThreadLocalStream | Device | mlx.core.DeviceType | None = None) → array
```

The inverse of [hfft()](mlx.core.fft.hfft.md#mlx.core.fft.hfft).

**Parameters:**

- **a** ([array](mlx.core.array.md#mlx.core.array)) – The real input array.
- **n** ([int](https://docs.python.org/3/builtins/functions.html#int), *optional*) – Size of the transformed axis. The
corresponding axis in the input is truncated or padded with
zeros to match `n`. The default value is `a.shape[axis]`.
- **axis** ([int](https://docs.python.org/3/builtins/functions.html#int), *optional*) – Axis along which to perform the FFT. The
default is `-1`.
- **norm** ([str](https://docs.python.org/3/builtins/stdtypes.html#str), *optional*) – One of `"backward"`, `"ortho"`, or
`"forward"`. Default is `"backward"`.

**Returns:**
: The complex array containing the inverse of [hfft()](mlx.core.fft.hfft.md#mlx.core.fft.hfft).

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
