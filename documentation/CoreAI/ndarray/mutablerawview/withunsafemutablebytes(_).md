# withUnsafeMutableBytes(_:)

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
@export(implementation)
consuming func withUnsafeMutableBytes<R, E>(_ body: (UnsafeMutableRawPointer, Span<Int>, Span<Int>) throws(E) -> R) throws(E) -> R where E : Error
```

## Return Value

The value returned by the closure.

## Discussion

- body: The closure to be invoked with a mutable raw pointer to the first element, as well as shape and strides of the view.

You are responsible for reading the `strides` passed in when indexing the backing data. If the view has an [`interleaveLayout`](./interleavelayout.md), the strides for that dimension are block strides and must be interpreted accordingly — see [`NDArray.InterleaveLayout`](../interleavelayout-swift.struct.md).


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/withunsafemutablebytes(_:))*