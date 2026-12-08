# restorationID

**Framework**: AudioAccessoryKit  
**Kind**: property  
**Role**: Instance Property

An identifier that the system uses to wake your extension when sensor data arrives for the accessory.

**Availability**:
- iOS 27.0+

## Declaration

```swift
final let restorationID: String?
```

## Discussion

When the system wakes your extension from suspension, compare the value of this property to its previous value. An equal value means the new session corresponds to same accessory as before, and that you can resume sending it sensor data.

This property is `nil` when the system can’t provide a restoration ID for the accessory’s underlying connection.

## See Also

### Inspecting the session
- [var isHeadTrackingActive: Bool](./isheadtrackingactive.md)
  A value that indicates whether head tracking is on for the accessory.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/session/restorationid)*