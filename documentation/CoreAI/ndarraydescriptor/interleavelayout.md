# interleaveLayout

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.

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
var interleaveLayout: NDArray.InterleaveLayout? { get }
```

## Mentions

- [Accessing multidimensional array data](../accessing-multidimensional-array-data.md)

## Discussion

In the common case where the model was not explicitly converted with interleave specified on a tensor, this property will be `nil`.

See [`NDArray.InterleaveLayout`](../ndarray/interleavelayout-swift.struct.md) for full documentation on interleaved layouts.

## See Also

### Inspecting descriptor properties
- [var shape: [Int]](./shape.md)
  The length of each dimension of the array.
- [var scalarType: NDArray.ScalarType](./scalartype.md)
  The scalar type of the array.
- [var rank: Int](./rank.md)
  The number of dimensions in the array.
- [var hasDynamicShape: Bool](./hasdynamicshape.md)
  A Boolean value that indicates whether the shape has any dynamic dimensions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarraydescriptor/interleavelayout)*