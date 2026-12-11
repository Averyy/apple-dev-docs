# pixelBuffer

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

Consume this value to access the underlying pixel buffer once any pending write is complete.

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
var pixelBuffer: CVMutablePixelBuffer? { get async throws }
```

## Return Value

The underlying pixel buffer or `nil` if this was not an image value.

## See Also

### Accessing an async mutable value
- [var ndArray: NDArray?](./ndarray.md)
  Consume this value to access the underlying NDArray once any pending write is complete.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/pixelbuffer)*