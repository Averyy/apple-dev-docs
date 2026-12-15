# standard

**Framework**: RealityKit  
**Kind**: property  
**Role**: Type Property

Reduces the texture file size while preserving most details.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
static var standard: Entity.WriteOptions.TextureQuality { get }
```

## See Also

### Choosing a quality level
- [static var medium: Entity.WriteOptions.TextureQuality](./medium.md)
  Reduces more the texture file size. RealityKit might not preserve fine details to reach a small file size.
- [static var low: Entity.WriteOptions.TextureQuality](./low.md)
  Aggressively reduces the texture file size. RealityKit can suppress some visual details to reach the smallest file size.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/entity/writeoptions/texturequality/standard)*