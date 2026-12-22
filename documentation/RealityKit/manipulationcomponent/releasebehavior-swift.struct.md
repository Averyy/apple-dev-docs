# ManipulationComponent.ReleaseBehavior

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A behavior describing the path the object takes when it’s released after an interaction.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
struct ReleaseBehavior
```

## Topics

### Type Properties
- [static var reset: ManipulationComponent.ReleaseBehavior](./releasebehavior-swift.struct/reset.md)
  The object animates back to its initial pose relative to its parent.
- [static var stay: ManipulationComponent.ReleaseBehavior](./releasebehavior-swift.struct/stay.md)
  The object stops immediately when released.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Supporting types
- [ManipulationComponent.AudioConfiguration](./audioconfiguration-swift.struct.md)
  A configuration for audio playback during an interaction.
- [ManipulationComponent.Dynamics](./dynamics-swift.struct.md)
  Settings that allow customization of the interaction behavior per target.
- [ManipulationComponent.HitTarget](./hittarget.md)
  A component that redirects input to a different entity with a `ManipulationComponent`.
- [ManipulationComponent.InputDevice](./inputdevice.md)
  Describes an input device like a hand or a trackpad.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/manipulationcomponent/releasebehavior-swift.struct)*