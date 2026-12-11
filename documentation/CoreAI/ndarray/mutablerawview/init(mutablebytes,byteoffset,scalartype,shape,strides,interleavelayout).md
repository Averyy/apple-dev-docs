# init(mutableBytes:byteOffset:scalarType:shape:strides:interleaveLayout:)

**Framework**: Core AI  
**Kind**: init  
**Role**: Initializer

Initialize a raw view from existing raw memory, interpreted as the specified scalar type.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
init(mutableBytes: consuming MutableRawSpan, byteOffset: Int = 0, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int] = [], interleaveLayout: NDArray.InterleaveLayout? = nil)
```

## Discussion

The lifetime of the resulting view copies the lifetime of the provided span.

Note that the provided `scalarType` will be stored and later checked if you attempt to convert the raw view to a typed view.

```swift
let myBytes: MutableRawSpan = ...
let ndArrayMutableRawView = NDArray.MutableRawView(bytes: myBytes, scalarType: .float32, shape: [4, 5])

// This conversion is checked. If the type does not match the originally provided scalar type
// it will trap at runtime.
let floatView = ndArrayMutableRawView.view(as: Float32.self)
```

Also note that the `shape/strides` must not be able to produce offsets that go outside of the range of `mutableBytes`.

**Performance note**: Making an ndArray view from a normal VM pointer to be used as an input or backing of an [`InferenceFunction`](../../inferencefunction.md) could be a performance anti-pattern if you intend to pass the same underlying memory in repeatedly to many inferences. This can be a function of which compute units the model was specialized for. For example if the inference function runs compute on the GPU or Neural Engine, you may incur a copy of the view into the required memory primitive if it cannot be toll-free converted.

- bytes: The raw bytes to be referenced by the resulting view.
- byteOffset: The offset into the span to be interpreted as the start of this view.
- scalarType: The type of scalars in the provided span.
- shape: The shape of the resulting view.
- strides: The strides of the resulting view. If left empty, they will be computed as contiguous row-major.
- interleaveLayout: Which dimension is interleaved and by what factor. See [`NDArray.InterleaveLayout`](../interleavelayout-swift.struct.md).

## See Also

### Creating a mutable raw view
- [init(metalBuffer: borrowing any MTLBuffer, byteOffset: Int, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int], interleaveLayout: NDArray.InterleaveLayout?)](./init%28metalbuffer,byteoffset,scalartype,shape,strides,interleavelayout%29.md)
  Initialize a raw view from an existing metal buffer, interpreted as the specified scalar type.
- [init(ioSurface: borrowing IOSurface, byteOffset: Int, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int], interleaveLayout: NDArray.InterleaveLayout?)](./init%28iosurface,byteoffset,scalartype,shape,strides,interleavelayout%29.md)
  Initialize a mutable raw view from an existing IOSurface, interpreted as the specified scalar type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/init(mutablebytes:byteoffset:scalartype:shape:strides:interleavelayout:))*