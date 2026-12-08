# headTrackingStateDidChange(isActive:)

**Framework**: AudioAccessoryKit  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Notifies the handler when someone adjusts the system Head Tracking setting for the accessory.

**Availability**:
- iOS 27.0+

## Declaration

```swift
func headTrackingStateDidChange(isActive: Bool)
```

## Discussion

A person adjusts the system Head Tracking setting in Settings or Control Center.

When `true`, sample the accessory’s head-tracking sensor and forward the samples through [`sendDataToAudioExtension(_:)`](../session/senddatatoaudioextension%28_%29.md). When `false`, stop sampling.

## Parameters

- `isActive`: A value that indicates whether the system Head Tracking setting is on.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/audioaccessoryheadtracking/handler/headtrackingstatedidchange(isactive:))*