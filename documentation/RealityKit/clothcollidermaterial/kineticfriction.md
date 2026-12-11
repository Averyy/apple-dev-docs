# kineticFriction

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The friction the collider applies to contacting cloth body particles with relative motion.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var kineticFriction: Float { get set }
```

## Discussion

Must be non-negative; negative values are clamped to zero. The default value is `0.7`.

## See Also

### Configuring friction
- [var staticFriction: Float](./staticfriction.md)
  The friction the collider applies to contacting cloth body particles with no relative motion.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothcollidermaterial/kineticfriction)*