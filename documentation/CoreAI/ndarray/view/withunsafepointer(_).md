# withUnsafePointer(_:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Instance Method

Invokes the provided closure with the backing data and memory layout of this view.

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
func withUnsafePointer<R, E>(_ body: (UnsafePointer<Element>, Span<Int>, Span<Int>) throws(E) -> R) throws(E) -> R where E : Error
```

Available when `Element` conforms to `BitwiseCopyable`.

## Mentions

- [Accessing multidimensional array data](../../accessing-multidimensional-array-data.md)

## Return Value

The value returned by the closure.

## Discussion

- body: The closure to be invoked with a pointer to the first element, as well as shape and strides of the view.

> **Note**: This function is intended for situations where you may not be working with contiguous layouts, and as such cannot use `contiguousElements`. You are responsible for reading the `strides` passed in when indexing the backing data. If the view has an [`interleaveLayout`](./interleavelayout.md), the strides for that dimension are block strides and must be interpreted accordingly — see [`NDArray.InterleaveLayout`](../interleavelayout-swift.struct.md).


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/view/withunsafepointer(_:))*