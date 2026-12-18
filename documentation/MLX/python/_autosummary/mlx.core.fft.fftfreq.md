---
source: MLX
framework: MLX
url: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.fft.fftfreq.html
---

# mlx.core.fft.fftfreq

```python
fftfreq(n: int, d: float = 1.0, dtype: Dtype | None = None, stream: Stream | ThreadLocalStream | Device | mlx.core.DeviceType | None = None) → array
```

Return the discrete Fourier Transform sample frequencies.

**Parameters:**

- **n** ([int](https://docs.python.org/3/builtins/functions.html#int)) – Window length.
- **d** ([float](https://docs.python.org/3/builtins/functions.html#float), *optional*) – Sample spacing. The default is `1.0`.
- **dtype** ([dtype](mlx.core.array.dtype.md#mlx.core.array.dtype), *optional*) – The desired data type of the output array.
- **float32.** (*The default is*)

**Returns:**
: The sample frequencies as a one-dimensional array of type `dtype`.

**Return type:**
: [array](mlx.core.array.md#mlx.core.array)
