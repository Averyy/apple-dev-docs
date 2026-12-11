# weight

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The weight by which the body will be pulled towards this target shape.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var weight: Float
```

## Discussion

Clamped between 0 and 1. A weight of 0 will effectively inactivate the target shape.

## See Also

### Configuring the target shape
- [var space: ClothCoordinateSpace](./space.md)
  The space in which the position constraints are defined.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothbodycomponent/targetshape/weight)*