# init(unsafeBuffer:byteOffset:scalarType:shape:strides:interleaveLayout:)

**Framework**: Core AI  
**Kind**: init  
**Role**: Initializer

Creates an async ndArray value that directly references the provided metal buffer, interpreted as the specified scalar type and shape.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(unsafeBuffer: consuming any MTLBuffer, byteOffset: Int = 0, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int] = [], interleaveLayout: NDArray.InterleaveLayout? = nil)
```

## Discussion

`unsafeBuffer` must have `shared` storage mode.

Initializing an async value this way requires that you manually ensure the provided metal buffer is not mutated while this value is being used by an inference function.

- unsafeBuffer: The metal buffer to be referenced by the resulting value.
- byteOffset: The offset into this metal buffer to be interpreted as the start of this value.
- scalarType: The type of scalars in the provided buffer.
- shape: The shape of the resulting value.
- strides: The strides of the resulting value. If left empty, they will be computed as contiguous row-major.
- interleaveLayout: Which dimension is interleaved and by what factor. See [`NDArray.InterleaveLayout`](../../ndarray/interleavelayout-swift.struct.md).

## See Also

### Creating an async value
- [init(CVReadOnlyPixelBuffer)](./init%28_%29-5qtut.md)
  Initialize the `AsyncValue` holding the provided pixel buffer.
- [init(consuming InferenceFunction.AsyncMutableValue)](./init%28_%29-90hbj.md)
  Initialize an async value from an existing mutable async value.
- [init(consuming NDArray)](./init%28_%29-9wk3.md)
  Initialize the `AsyncValue` holding the provided ndArray.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/init(unsafebuffer:byteoffset:scalartype:shape:strides:interleavelayout:))*