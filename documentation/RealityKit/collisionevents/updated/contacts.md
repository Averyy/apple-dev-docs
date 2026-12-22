# contacts

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

All contacts between the collision pair. Empty if all contact information is not requested.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
var contacts: [Contact] { get }
```

## See Also

### Characterizing the collision
- [let impulse: Float](./impulse.md)
  The total impulse in this collision pair obtained by adding up all the individual impulses applied at each contact point
- [let position: SIMD3<Float>](./position.md)
  A position representing the estimated point of contact.
- [var impulseDirection: SIMD3<Float>](./impulsedirection.md)
  The direction of the total impulse in scene coordinate space.
- [var penetrationDistance: Float](./penetrationdistance.md)
  The estimated distance of overlap between the two colliding entities in scene coordinate space.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/collisionevents/updated/contacts)*