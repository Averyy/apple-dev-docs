# processPresentationCommands(for:)

**Framework**: Immersive Media Support  
**Kind**: method  
**Role**: Instance Method

Processes the commands and updates the publishers exported by this reader when called by the application (e.g. render/playback loop)

**Availability**:
- iOS 26.4+
- iPadOS 26.4+
- Mac Catalyst 26.4+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
func processPresentationCommands(for presentationTimeStamp: CMTime)
```

## Parameters

- `presentationTimeStamp`: The current presentation time to query metadata.

## See Also

### Instance Methods
- [func outputPresentationCommands(for: CMTime) -> [PresentationCommand]?](./outputpresentationcommands%28for%29.md)
  This function returns all presentation commands to be muxed into an MOV during an `AVAssetWriter` session. Don’t use this function for playback rendering.


---

*[View on Apple Developer](https://developer.apple.com/documentation/immersivemediasupport/presentationdescriptorreader/processpresentationcommands(for:))*