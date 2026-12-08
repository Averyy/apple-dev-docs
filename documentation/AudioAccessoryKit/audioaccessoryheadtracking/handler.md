# AudioAccessoryHeadTracking.Handler

**Framework**: AudioAccessoryKit  
**Kind**: protocol  
**Role**: Protocol

A protocol that receives Spatial Audio state changes and forwards head-tracking sensor data to the system.

**Availability**:
- iOS 27.0+

## Declaration

```swift
protocol Handler : Sendable
```

## Overview

Adopt this protocol in your accessory data-provider extension to support Spatial Audio. The system calls [`activate(for:)`](./handler/activate%28for%29.md) when a session starts, and delivers state changes through [`headTrackingStateDidChange(isActive:)`](./handler/headtrackingstatedidchange%28isactive%29.md).

When the session ends, the framework calls [`invalidate()`](./handler/invalidate%28%29.md). Save the [`AudioAccessoryHeadTracking.Session`](./session.md) instance that [`activate(for:)`](./handler/activate%28for%29.md) returns to forward sensor data while the session is active.

Sensor-stream data arrives through [`sendDataToAudioExtension(_:)`](./session/senddatatoaudioextension%28_%29.md). Configuration acknowledgements and vendor-specific messages, on the other hand, arrive through [`handleAccessorySensorMessage(_:)`](./handler/handleaccessorysensormessage%28_%29.md).

## Topics

### Handling the session life cycle
- [func activate(for: AudioAccessoryHeadTracking.Session)](./handler/activate%28for%29.md)
  Notifies the handler that a head-tracking session starts.
- [func invalidate()](./handler/invalidate%28%29.md)
  Notifies the handler when the head-tracking session ends.
### Responding to state changes
- [func headTrackingStateDidChange(isActive: Bool)](./handler/headtrackingstatedidchange%28isactive%29.md)
  Notifies the handler when someone adjusts the system Head Tracking setting for the accessory.
### Receiving transport messages
- [func handleAccessorySensorMessage(TransportMessage)](./handler/handleaccessorysensormessage%28_%29.md)
  Notifies the handler when your transport extension sends a message.

## Relationships

### Inherits From
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/handler)*