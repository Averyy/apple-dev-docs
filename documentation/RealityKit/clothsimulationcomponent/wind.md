# wind

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The wind force affecting all the cloth bodies in the simulation, in Newtons.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var wind: SIMD3<Float>
```

## Discussion

The magnitude of the force applied to each particle depends on the angle between the wind direction and the particle’s normal. Full force is applied when the wind is aligned with the normal, and no force is applied when the wind is perpendicular to the normal.

Expressed in the simulation root entity’s local coordinate space. The default value is (0, 0, 0).

## See Also

### Applying forces
- [var gravity: SIMD3<Float>](./gravity.md)
  The gravitational acceleration for the bodies in the simulation, in m/s².
- [var dampingFactor: Float](./dampingfactor.md)
  The damping factor affecting all the cloth bodies in the simulation. The expected range is between 0 and 1 (included).


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothsimulationcomponent/wind)*