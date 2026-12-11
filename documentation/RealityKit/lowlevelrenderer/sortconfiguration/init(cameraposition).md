# init(cameraPosition:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a sort configuration with the given camera position.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
init(cameraPosition: SIMD3<Float>)
```

## Parameters

- `cameraPosition`: The camera position to use for depth sorting.

## See Also

### Creating a sort configuration
- [var cameraPosition: SIMD3<Float>](./cameraposition.md)
  The camera position used to compute per-instance back-to-front sort distances for transparent draw calls.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowlevelrenderer/sortconfiguration/init(cameraposition:))*