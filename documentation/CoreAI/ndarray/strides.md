# strides

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

The distance, in elements, between consecutive values along each dimension.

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
var strides: [Int] { get }
```

## Discussion

The strides array has the same number of elements as [`shape`](./shape.md), where `strides[i]` describes the distance between consecutive elements in the `i`th dimension.

## See Also

### Inspecting an array
- [var shape: [Int]](./shape.md)
  The length of each dimension of the array.
- [var scalarType: NDArray.ScalarType](./scalartype-swift.property.md)
  The scalar type of the array.
- [var interleaveLayout: NDArray.InterleaveLayout?](./interleavelayout-swift.property.md)
  Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/strides)*