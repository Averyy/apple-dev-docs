# isHeadTrackingActive

**Framework**: AudioAccessoryKit  
**Kind**: property  
**Role**: Instance Property

A value that indicates whether head tracking is on for the accessory.

**Availability**:
- iOS 27.0+

## Declaration

```swift
final var isHeadTrackingActive: Bool { get }
```

## Discussion

Read this property at the start of a session to set up the extension’s initial state. After that, check [`headTrackingStateDidChange(isActive:)`](../handler/headtrackingstatedidchange%28isactive%29.md) for head-tracking status updates.

## See Also

### Inspecting the session
- [let restorationID: String?](./restorationid.md)
  An identifier that the system uses to wake your extension when sensor data arrives for the accessory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/session/isheadtrackingactive)*