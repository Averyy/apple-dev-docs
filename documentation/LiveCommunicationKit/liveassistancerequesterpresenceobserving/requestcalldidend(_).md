# requestCallDidEnd(_:)

**Framework**: LiveCommunicationKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Tells the extension that the call ended on the requester’s device, and the request ended with it.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
@MainActor
func requestCallDidEnd(_ request: LiveAssistanceRequest) async
```

## Discussion

The framework calls this once, even if it already called [`requesterDidLeave(_:)`](./requesterdidleave%28_%29.md). It doesn’t call any of these methods again for this request.

## Parameters

- `request`: The request whose call ended.


---

*[View on Apple Developer](https://developer.apple.com/documentation/livecommunicationkit/liveassistancerequesterpresenceobserving/requestcalldidend(_:))*