# AudioAccessoryError

**Framework**: AudioAccessoryKit  
**Kind**: enum  
**Role**: Enumeration

An error that occurs when the system can’t forward a frame of head-tracking sensor data to the Spatial Audio renderer.

**Availability**:
- iOS 27.0+

## Declaration

```swift
enum AudioAccessoryError
```

## Overview

Use these cases to identify why a call to [`sendDataToAudioExtension(_:)`](./audioaccessoryheadtracking/session/senddatatoaudioextension%28_%29.md) fails.

## Topics

### Error cases
- [AudioAccessoryError.invalidDataSize](./audioaccessoryerror/invaliddatasize.md)
  A value that indicates the sensor frame is empty or larger than 70 bytes.
- [AudioAccessoryError.notActivated](./audioaccessoryerror/notactivated.md)
  A value that indicates the session doesn’t have an active writer to forward sensor data to the system.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Error](../Swift/error.md)
- [Hashable](../Swift/hashable.md)
- [LocalizedError](../Foundation/localizederror.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Errors
- [AccessoryControlDevice.Error](./accessorycontroldevice/error.md)
  An error that occurs during audio accessory configuration operations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryerror)*