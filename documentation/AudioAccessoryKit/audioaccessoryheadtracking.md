# AudioAccessoryHeadTracking

**Framework**: AudioAccessoryKit  
**Kind**: class  
**Role**: Class

A class that forwards head-tracking sensor data from your audio accessory to the system’s Spatial Audio renderer.

**Availability**:
- iOS 27.0+

## Declaration

```swift
final class AudioAccessoryHeadTracking
```

## Overview

Head-tracked Spatial Audio keeps sound anchored in space as someone turns their head. For third-party headphones, the system needs a continuous stream of head-tracking sensor data from an inertial measurement unit (IMU) in the accessory. This class manages the accessory side of head tracking, which involves sending motion data to the system as a stream. Use this class in a data-provider extension ([`AccessoryDataProvider`](../AccessoryTransportExtension/accessorydataprovider.md)) to supply the stream. A rendering extension that you develop receives the forwarded data as [`AccessorySensorUpdates`](./accessorysensorupdates.md).

> **Note**: To render the spatialized audio, see [Rendering Spatial Audio from Bluetooth headphones](../AudioToolbox/rendering-spatial-audio-from-bluetooth-headphones.md).

The framework’s Spatial Audio implementation extends the *feature model* of Accessory Transport Extension. For more information on the feature model, see [Accessory features](../AccessoryTransportExtension/accessory-features.md). Declare the name of this class in a your data-provider extension so you can:

- Respond when the system turns head tracking on or off for the accessory, so you can start and stop IMU sampling.
- Forward each sensor frame from the accessory to the system, which delivers it to your audio-rendering extension.

## Topics

### Creating the feature
- [init(() -> any AudioAccessoryHeadTracking.Handler)](./audioaccessoryheadtracking/init%28_%29.md)
  Initializes a head-tracking feature with a handler factory that you provide.
### Handling head-tracking events
- [AudioAccessoryHeadTracking.Handler](./audioaccessoryheadtracking/handler.md)
  A protocol that receives Spatial Audio state changes and forwards head-tracking sensor data to the system.
### Forwarding sensor data
- [AudioAccessoryHeadTracking.Session](./audioaccessoryheadtracking/session.md)
  An object that forwards head-tracking sensor data from the accessory to the system’s Spatial Audio renderer.

## Relationships

### Conforms To
- [AccessoryFeature](../AccessoryTransportExtension/accessoryfeature.md)
- [AppExtensionPoint.Capability](../ExtensionFoundation/appextensionpoint/capability.md)
- [Identifiable](../Swift/identifiable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Spatial Audio
- [struct AccessorySensorUpdates](./accessorysensorupdates.md)
  An asynchronous sequence of raw head-tracking sensor frames from a connected audio accessory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking)*