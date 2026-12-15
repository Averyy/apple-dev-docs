# init(bounds:transform:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates an instance with an optional bounding box and transform.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
init(bounds: BoundingBox = BoundingBox.empty, transform: Transform = Transform.identity)
```

## Parameters

- `bounds`: An optional bounding box to specify the size of the generated 3D model. If you don’t pass a value, the initializer sets the bounding box to .empty, which tells RealityKit to calculate the object’s size.
- `transform`: An optional [`Transform`](../../../transform.md) that RealityKit applies to the object after it’s created. Use this to scale, rotate, or move the object before the session publishes the [`PhotogrammetrySession.Output.requestComplete(_:_:)`](../../output/requestcomplete%28_,_%29.md)

## See Also

### Creating a geometry instance
- [init(orientedBounds: OrientedBoundingBox, transform: Transform)](./init%28orientedbounds,transform%29.md)
  Creates an instance from an oriented bounding box and transform.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysession/request/geometry/init(bounds:transform:))*