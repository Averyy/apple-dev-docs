# requesterDidRejoin(_:)

**Framework**: LiveCommunicationKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Tells the extension that the person who made the request rejoined the call after leaving it.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
@MainActor
func requesterDidRejoin(_ request: LiveAssistanceRequest) async
```

## Parameters

- `request`: The request whose requester rejoined the call.

## See Also

### Observing requester presence
- [func requesterDidLeave(LiveAssistanceRequest) async](./requesterdidleave%28_%29.md)
  Tells the extension that the person who made the request left the call.


---

*[View on Apple Developer](https://developer.apple.com/documentation/livecommunicationkit/liveassistancerequesterpresenceobserving/requesterdidrejoin(_:))*