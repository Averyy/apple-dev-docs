# pixelBuffer

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

Consume this value to access the underlying pixel buffer.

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
var pixelBuffer: CVMutablePixelBuffer? { get }
```

## Mentions

- [Integrating on-device AI models in your app with Core AI](../integrating-on-device-ai-models-in-your-app-with-core-ai.md)

## Return Value

The underlying pixel buffer or `nil` if this was not an image value.

## See Also

### Inspecting a value
- [var kind: InferenceValue.Kind](./kind-swift.property.md)
  The kind of data this value contains.
- [var ndArray: NDArray?](./ndarray.md)
  The array that the value wraps.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencevalue/pixelbuffer)*