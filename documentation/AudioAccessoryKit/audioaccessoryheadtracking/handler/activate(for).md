# activate(for:)

**Framework**: AudioAccessoryKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Notifies the handler that a head-tracking session starts.

**Availability**:
- iOS 27.0+

## Declaration

```swift
func activate(for session: AudioAccessoryHeadTracking.Session)
```

## Discussion

Read the session’s [`restorationID`](../session/restorationid.md) property in this method if your extension needs to resume accessory sensor delivery after the system wakes from a previous suspension.

## Parameters

- `session`: A reference to the session through which your handler forwards sensor data to the system’s Spatial Audio renderer.

## See Also

### Handling the session life cycle
- [func invalidate()](./invalidate%28%29.md)
  Notifies the handler when the head-tracking session ends.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/handler/activate(for:))*