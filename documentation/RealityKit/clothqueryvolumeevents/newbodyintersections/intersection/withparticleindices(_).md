# withParticleIndices(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Provides access to the indices of particles that intersected the volume.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
func withParticleIndices<Result>(_ callback: (Span<UInt32>) -> Result) -> Result
```

## Return Value

The value returned by `callback`.

## Discussion

This span is only available during the subscription callback of this event. The provided span is only valid for the lifetime of the callback.

## Parameters

- `callback`: A closure that receives a span over the intersecting particle indices.

## See Also

### Inspecting the intersection
- [let bodyEntity: Entity](./bodyentity.md)
  The entity of the body that intersected the volume.
- [var bodyComponent: ClothBodyComponent?](./bodycomponent.md)
  The [`ClothBodyComponent`](../../../clothbodycomponent.md) of the intersecting body, if still present on the entity.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothqueryvolumeevents/newbodyintersections/intersection/withparticleindices(_:))*