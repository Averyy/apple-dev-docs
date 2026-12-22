# ManipulationComponent.InputDevice

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

Describes an input device like a hand or a trackpad.

**Availability**:
- visionOS 26.0+

## Declaration

```swift
struct InputDevice
```

## Topics

### Instance Properties
- [var chirality: ManipulationComponent.InputDevice.Chirality?](./inputdevice/chirality-swift.property.md)
  The hand chirality (left or right) of this input device, or `nil` if this input device has no hand chirality.
- [var kind: ManipulationComponent.InputDevice.Kind](./inputdevice/kind-swift.property.md)
  The kind of this input device.
- [var pose: Pose3DFloat?](./inputdevice/pose.md)
  The pose of this input device, or `nil` if this input device has no pose.
### Enumerations
- [ManipulationComponent.InputDevice.Chirality](./inputdevice/chirality-swift.enum.md)
  Describes hand chirality (left or right) of an input device.
- [ManipulationComponent.InputDevice.Kind](./inputdevice/kind-swift.enum.md)
  Describes the kind of an input device.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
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
- [ManipulationComponent.ReleaseBehavior](./releasebehavior-swift.struct.md)
  A behavior describing the path the object takes when it’s released after an interaction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/manipulationcomponent/inputdevice)*