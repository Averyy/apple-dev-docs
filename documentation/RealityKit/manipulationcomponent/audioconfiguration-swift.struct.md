# ManipulationComponent.AudioConfiguration

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

A configuration for audio playback during an interaction.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
struct AudioConfiguration
```

## Topics

### Type Properties
- [static var `default`: ManipulationComponent.AudioConfiguration](./audioconfiguration-swift.struct/default.md)
  The default configuration. The system will apply default sounds as the user interacts with the object.
- [static var none: ManipulationComponent.AudioConfiguration](./audioconfiguration-swift.struct/none.md)
  The system will not apply any sounds.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Supporting types
- [ManipulationComponent.Dynamics](./dynamics-swift.struct.md)
  Settings that allow customization of the interaction behavior per target.
- [ManipulationComponent.HitTarget](./hittarget.md)
  A component that redirects input to a different entity with a `ManipulationComponent`.
- [ManipulationComponent.InputDevice](./inputdevice.md)
  Describes an input device like a hand or a trackpad.
- [ManipulationComponent.ReleaseBehavior](./releasebehavior-swift.struct.md)
  A behavior describing the path the object takes when it’s released after an interaction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/manipulationcomponent/audioconfiguration-swift.struct)*