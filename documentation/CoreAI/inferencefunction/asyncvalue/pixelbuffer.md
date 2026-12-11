# pixelBuffer

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

Waits for any pending write access on the underlying pixel buffer to complete, then returns it.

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
final var pixelBuffer: CVReadOnlyPixelBuffer? { get async throws }
```

## Discussion

Returns `nil` if `kind` is not `.image`.

## See Also

### Accessing an async value
- [var kind: InferenceValue.Kind](./kind.md)
  The kind of inference value held by this async value.
- [var ndArray: NDArray?](./ndarray.md)
  Waits for any pending write access on the underlying ndArray to complete, then returns it.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/pixelbuffer)*