# shape

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

The length of each dimension of the array.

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
var shape: [Int] { get }
```

## See Also

### Inspecting an array
- [var scalarType: NDArray.ScalarType](./scalartype-swift.property.md)
  The scalar type of the array.
- [var strides: [Int]](./strides.md)
  The distance, in elements, between consecutive values along each dimension.
- [var interleaveLayout: NDArray.InterleaveLayout?](./interleavelayout-swift.property.md)
  Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/shape)*