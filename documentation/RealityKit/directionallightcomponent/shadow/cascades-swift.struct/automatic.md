# automatic

**Framework**: RealityKit  
**Kind**: property  
**Role**: Type Property

Allow the engine to determine the optimal number of shadow cascades to use – depending on the scene and camera configuration in any given frame.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static var automatic: DirectionalLightComponent.Shadow.Cascades { get }
```

## See Also

### Creating cascades
- [static func fixed(Int, bias: Float) -> DirectionalLightComponent.Shadow.Cascades](./fixed%28_,bias%29.md)
  Specify a fixed number of shadow cascades to use.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/directionallightcomponent/shadow/cascades-swift.struct/automatic)*