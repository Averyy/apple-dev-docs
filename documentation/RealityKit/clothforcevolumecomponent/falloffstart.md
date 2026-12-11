# falloffStart

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The depth (in meters) inside the volume at which the total force starts to linearly fall off.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var falloffStart: Float { get set }
```

## Discussion

For particles whose depth is greater than or equal to `falloffStart`, the full force is applied. For shallower particles, the force ramps linearly from zero at the volume surface to the full force at `falloffStart`. Must be non-negative; negative values are clamped to zero. Zero by default, which means the total force is fully applied to all intersecting particles.

## See Also

### Shaping the volume
- [var shape: ClothVolumeShape](./shape.md)
  The shape of the volume.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothforcevolumecomponent/falloffstart)*