# init(ioSurface:byteOffset:scalarType:shape:strides:interleaveLayout:)

**Framework**: Core AI  
**Kind**: init  
**Role**: Initializer

Initialize a mutable raw view from an existing IOSurface, interpreted as the specified scalar type.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(ioSurface: borrowing IOSurface, byteOffset: Int = 0, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int] = [], interleaveLayout: NDArray.InterleaveLayout? = nil)
```

## Discussion

Note that the pixel format of the IOSurface will be ignored and the `scalarType` you specify will be used. However the `shape` argument will be checked with respect to the `height/width` fields of the IOSurface. For the `height` and `width` fields of the IOSurface, they must meet one of the following conditions:

1. The height/width must be unspecified in which case the `shape` parameter is unconstrained.
2. If the `height/width` fields are present, then the final dimension of `shape` must be equal to `width`, and the product of the remaining dimensions must be equal to `height`.

You are responsible for having locked the base address of the IOSurface before constructing the view from it.

Note that the provided `scalarType` will be stored and later checked if you attempt to convert the raw view to a typed view.

Also note that the `shape/strides` must not be able to produce offsets that go outside of the range of the IOSurface.

This initializer is unsafe, you are responsible for ensuring that no other code reads or writes the IOSurface while the resulting view is alive.

- ioSurface: The IOSurface to be referenced by the resulting view.
- byteOffset: The offset into this IOSurface to be interpreted as the start of this view.
- scalarType: The type of scalars in the provided span.
- shape: The shape of the resulting view.
- strides: The strides of the resulting view. If left empty, they will be computed as contiguous row-major.
- interleaveLayout: Which dimension is interleaved and by what factor. See [`NDArray.InterleaveLayout`](../interleavelayout-swift.struct.md).

## See Also

### Creating a mutable raw view
- [init(mutableBytes: consuming MutableRawSpan, byteOffset: Int, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int], interleaveLayout: NDArray.InterleaveLayout?)](./init%28mutablebytes,byteoffset,scalartype,shape,strides,interleavelayout%29.md)
  Initialize a raw view from existing raw memory, interpreted as the specified scalar type.
- [init(metalBuffer: borrowing any MTLBuffer, byteOffset: Int, scalarType: NDArray.ScalarType, shape: [Int], strides: [Int], interleaveLayout: NDArray.InterleaveLayout?)](./init%28metalbuffer,byteoffset,scalartype,shape,strides,interleavelayout%29.md)
  Initialize a raw view from an existing metal buffer, interpreted as the specified scalar type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/init(iosurface:byteoffset:scalartype:shape:strides:interleavelayout:))*