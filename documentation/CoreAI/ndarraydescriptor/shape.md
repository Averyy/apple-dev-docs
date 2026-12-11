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

## Discussion

The shape contains [`rank`](./rank.md) elements. A value of `-1` in any dimension indicates a dynamic size.

## See Also

### Inspecting descriptor properties
- [var scalarType: NDArray.ScalarType](./scalartype.md)
  The scalar type of the array.
- [var rank: Int](./rank.md)
  The number of dimensions in the array.
- [var hasDynamicShape: Bool](./hasdynamicshape.md)
  A Boolean value that indicates whether the shape has any dynamic dimensions.
- [var interleaveLayout: NDArray.InterleaveLayout?](./interleavelayout.md)
  Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarraydescriptor/shape)*