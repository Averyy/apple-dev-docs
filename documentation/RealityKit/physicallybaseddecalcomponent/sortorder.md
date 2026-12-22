# sortOrder

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The sort layer for the decal. Higher layers show up on top of lower layers.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var sortOrder: Int32
```

## See Also

### Controlling decal rendering
- [var layers: RenderLayer.Set](./layers.md)
  The layers this decal affects. Only entities whose [`layers`](../renderlayercomponent/layers.md) intersect with these layers will be affected.
- [var receiverEntities: Set<Entity>](./receiverentities.md)
  An optional set of receiver entities that are not part of any layers. The limit on the number of receiver entities is 8, extra entities are ignored.
- [var bounds: SIMD3<Float>](./bounds.md)
  The bounds of the decal volume defined in entity local space.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/physicallybaseddecalcomponent/sortorder)*