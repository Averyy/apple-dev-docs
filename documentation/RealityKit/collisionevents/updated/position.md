# position

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A position representing the estimated point of contact.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.0+
- macOS 10.15+
- tvOS 26.0+
- visionOS

## Declaration

```swift
let position: SIMD3<Float>
```

## Discussion

The point is an average calculated from the intersecting shapes. It’s specified in the coordinate space of the physics simulation, which means it’s relative to [`nearestSimulationEntity(for:)`](../../physicssimulationcomponent/nearestsimulationentity%28for%29.md). If the physics origin is `nil`, the point is given in scene space.

## See Also

### Characterizing the collision
- [let impulse: Float](./impulse.md)
  The total impulse in this collision pair obtained by adding up all the individual impulses applied at each contact point
- [var contacts: [Contact]](./contacts.md)
  All contacts between the collision pair. Empty if all contact information is not requested.
- [var impulseDirection: SIMD3<Float>](./impulsedirection.md)
  The direction of the total impulse in scene coordinate space.
- [var penetrationDistance: Float](./penetrationdistance.md)
  The estimated distance of overlap between the two colliding entities in scene coordinate space.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/collisionevents/updated/position)*