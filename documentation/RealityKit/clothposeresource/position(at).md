# position(at:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Returns the position of the vertex at the given index.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
final func position(at vertexIndex: UInt32) -> SIMD3<Float>
```

## Return Value

The position of the specified vertex.

## Parameters

- `vertexIndex`: Index of the vertex to get the position for.

## See Also

### Accessing pose positions
- [func withPositions<Result>((Span<SIMD3<Float>>) -> Result) -> Result](./withpositions%28_%29.md)
  Provides access to the positions of all the vertices within a callback.
- [var vertexCount: Int](./vertexcount.md)
  The number of vertices in the pose resource.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothposeresource/position(at:))*