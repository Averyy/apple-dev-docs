# handleAccessorySensorMessage(_:)

**Framework**: AudioAccessoryKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Notifies the handler when your transport extension sends a message.

**Availability**:
- iOS 27.0+

## Declaration

```swift
func handleAccessorySensorMessage(_ message: TransportMessage)
```

## Discussion

Use this method to handle messages from your transport extension other than sensor data, such as configuration acknowledgements or vendor-specific messages.

## Parameters

- `message`: The message that your transport extension sends.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/handler/handleaccessorysensormessage(_:))*