---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.fft.hfft.html
---

# mlx.core.fft.hfft

```python
hfft(a: array, n: int | None = None, axis: int = -1, norm: str = 'backward', stream: Stream | ThreadLocalStream | Device | mlx.core.DeviceType | None = None) → array
```

One dimensional discrete Hermitian Fourier Transform on a complex input.

**Parameters:**

- **a** ([array](mlx.core.array.md#mlx.core.array)) – The complex input array.
- **n** ([int](https://docs.python.org/3/builtins/functions.html#int), *optional*) – Size of the transformed axis. `n` is the output
length, the input spectrum is adjusted to `n // 2 + 1` and when
omitted defaults to `2 * (a.shape[axis] - 1)`.
- **axis** ([int](https://docs.python.org/3/builtins/functions.html#int), *optional*) – Axis along which to perform the FFT. The
default is `-1`.
- **norm** ([str](https://docs.python.org/3/builtins/stdtypes.html#str), *optional*) – One of `"backward"`, `"ortho"`, or
`"forward"`. Default is `"backward"`.

**Returns:**
: The Hermitian DFT of the input along the given axis. The output
data type will be real.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
