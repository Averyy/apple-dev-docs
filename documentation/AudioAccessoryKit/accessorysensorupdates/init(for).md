# init(for:)

**Framework**: AudioAccessoryKit  
**Kind**: init  
**Role**: Initializer

Initializes a sensor update sequence for the specified accessory.

**Availability**:
- iOS 27.0+

## Declaration

```swift
init(for accessoryIdentifier: String)
```

## Discussion

Every iterator that you create from this sequence, or from a copy of it, receives its packets over a shared XPC connection. The system begins acquiring XPC resources after the first iteration begins.

## Parameters

- `accessoryIdentifier`: The [`deviceUID`](../../AudioToolbox/auheadtrackingbinauralrenderer/deviceuid.md) that identifies the accessory from the Audio Unit initialization parameters that the system passes to your audio-rendering extension.


---

*[View on Apple Developer](https://developer.apple.com/documentation/audioaccessorykit/accessorysensorupdates/init(for:))*