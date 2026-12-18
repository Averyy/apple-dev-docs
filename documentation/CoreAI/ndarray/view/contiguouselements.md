# contiguousElements

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

Returns a `Span` over the backing memory of this view if the memory is in a contiguous layout, otherwise returns `nil`.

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
var contiguousElements: Span<Element>? { get }
```

Available when `Element` conforms to `BitwiseCopyable`.

## Mentions

- [Accessing multidimensional array data](../../accessing-multidimensional-array-data.md)

## Discussion

> **Note**: `contiguous` here refers to elements in row-major order with zero padding.

## See Also

### Accessing elements
- [subscript<let rank : Int>(scalarAt _: InlineArray<rank, Int>) -> Element](./subscript%28scalarat%29.md)
  Access the element at a multi-dimensional `index`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/view/contiguouselements)*