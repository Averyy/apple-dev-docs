# withCollisions(_:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Instance Method

Provides access to the collisions with cloth bodies that took place.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+

## Declaration

```swift
func withCollisions<Result>(_ callback: (Span<ClothColliderEvents.NewBodyCollisions.Collision>) -> Result) -> Result
```

## Return Value

The value returned by `callback`.

## Discussion

This span is only available during the subscription callback of this event. The provided span is only valid for the lifetime of the callback.

## Parameters

- `callback`: A closure that receives a span over the collisions.

## See Also

### Accessing collision data
- [ClothColliderEvents.NewBodyCollisions.Collision](./collision.md)
  A collision with a cloth body.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/clothcolliderevents/newbodycollisions/withcollisions(_:))*