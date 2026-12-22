# isStatic

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether the collider is static.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
var isStatic: Bool { get set }
```

## Discussion

When an object is static the physics engine recognizes that the object isn’t moving, which typically improves performance.

## See Also

### Setting the collision mode
- [var mode: CollisionComponent.Mode](./mode-swift.property.md)
  The collision mode.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/collisioncomponent/isstatic)*