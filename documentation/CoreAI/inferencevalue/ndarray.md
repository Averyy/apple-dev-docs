# ndArray

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

The array that the value wraps.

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
var ndArray: NDArray? { get }
```

## Discussion

This property is `nil` when the value contains an image instead of an array. Accessing this property consumes the value and transfers ownership of the array to the caller.

## See Also

### Inspecting a value
- [var kind: InferenceValue.Kind](./kind-swift.property.md)
  The kind of data this value contains.
- [var pixelBuffer: CVMutablePixelBuffer?](./pixelbuffer.md)
  Consume this value to access the underlying pixel buffer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencevalue/ndarray)*