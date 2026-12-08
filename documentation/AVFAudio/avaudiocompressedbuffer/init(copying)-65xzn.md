# init(copying:)

**Framework**: AVFAudio  
**Kind**: init  
**Role**: Initializer

Creates a mutable buffer by copying another compressed buffer’s audio data.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
convenience init(copying source: AVAudioCompressedBuffer)
```

## Discussion

This initializer allocates a new mutable buffer and copies all compressed audio data.

## Parameters

- `source`: The source compressed buffer to copy from.


---

*[View on Apple Developer](https://developer.apple.com/documentation/avfaudio/avaudiocompressedbuffer/init(copying:)-65xzn)*