# AudioAccessoryHeadTracking.Session

**Framework**: AudioAccessoryKit  
**Kind**: class  
**Role**: Class

An object that forwards head-tracking sensor data from the accessory to the system’s Spatial Audio renderer.

**Availability**:
- iOS 27.0+

## Declaration

```swift
final class Session
```

## Overview

The system provides your handler with this session by invoking [`activate(for:)`](./handler/activate%28for%29.md) when a head-tracking session starts, and invalidates the session by invoking [`invalidate()`](./handler/invalidate%28%29.md) when the session ends.

Forward head-tracking sensor data from your accessory through this session by calling [`sendDataToAudioExtension(_:)`](./session/senddatatoaudioextension%28_%29.md).

## Topics

### Inspecting the session
- [let restorationID: String?](./session/restorationid.md)
  An identifier that the system uses to wake your extension when sensor data arrives for the accessory.
- [var isHeadTrackingActive: Bool](./session/isheadtrackingactive.md)
  A value that indicates whether head tracking is on for the accessory.
### Forwarding sensor data
- [func sendDataToAudioExtension(Data) throws](./session/senddatatoaudioextension%28_%29.md)
  Forwards head-tracking sensor data from the accessory to the system’s Spatial Audio renderer.

## Relationships

### Conforms To
- [AccessoryFeatureSession](../../AccessoryTransportExtension/accessoryfeaturesession.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/session)*