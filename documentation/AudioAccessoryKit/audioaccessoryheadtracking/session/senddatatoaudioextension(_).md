# sendDataToAudioExtension(_:)

**Framework**: AudioAccessoryKit  
**Kind**: method  
**Role**: Instance Method

Forwards head-tracking sensor data from the accessory to the system’s Spatial Audio renderer.

**Availability**:
- iOS 27.0+

## Declaration

```swift
final func sendDataToAudioExtension(_ data: Data) throws
```

## Discussion

This method throws [`AudioAccessoryError.notActivated`](../../audioaccessoryerror/notactivated.md) if the session doesn’t have an active XPC connection to the system, such as before the system calls [`activate(for:)`](../handler/activate%28for%29.md) or after it calls [`invalidate()`](../handler/invalidate%28%29.md).

Define the byte format yourself and decode data that your rendering extension receives through [`AccessorySensorUpdates`](../../accessorysensorupdates.md) using the same format.

## Parameters

- `data`: The raw sensor frame. This method throws [`AudioAccessoryError.invalidDataSize`](../../audioaccessoryerror/invaliddatasize.md) if the frame isn’t between 1 and 70 bytes, inclusive.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/session/senddatatoaudioextension(_:))*