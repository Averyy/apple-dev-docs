# CollisionComponent.CollisionOptions

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The options set that defines how a collision object reports collisions.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
struct CollisionOptions
```

## Topics

### Type Properties
- [static let fullContactInformation: CollisionComponent.CollisionOptions](./collisionoptions-swift.struct/fullcontactinformation.md)
  Reports full contact information for collision events.
- [static let none: CollisionComponent.CollisionOptions](./collisionoptions-swift.struct/none.md)
  An option that reports the default collision information with dynamic collision objects.
- [static let `static`: CollisionComponent.CollisionOptions](./collisionoptions-swift.struct/static.md)
  Omits reporting collisions with static collision objects.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [ExpressibleByArrayLiteral](../../Swift/expressiblebyarrayliteral.md)
- [OptionSet](../../Swift/optionset.md)
- [RawRepresentable](../../Swift/rawrepresentable.md)
- [SetAlgebra](../../Swift/setalgebra.md)

## See Also

### Configuring collision reporting
- [var collisionOptions: CollisionComponent.CollisionOptions](./collisionoptions-swift.property.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/collisioncomponent/collisionoptions-swift.struct)*