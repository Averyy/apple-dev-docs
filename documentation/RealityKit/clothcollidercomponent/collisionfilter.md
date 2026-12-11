# collisionFilter

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

Defines the collision groups that the collider belongs to, and the mask used to determine which groups this collider affects.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var collisionFilter: ClothCollisionFilter
```

## Discussion

By default, the collision groups are set to `.defaultColliders`, and the mask is set to `.all`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothcollidercomponent/collisionfilter)*