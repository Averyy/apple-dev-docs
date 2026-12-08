# init(copying:)

**Framework**: AVFAudio  
**Kind**: init  
**Role**: Initializer

Creates a mutable buffer by copying a read-only buffer’s compressed audio data.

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
convenience init(copying readOnlyBuffer: AVReadOnlyAudioCompressedBuffer)
```

## Discussion

This initializer allocates a new mutable buffer and copies all compressed audio data from the read-only buffer.

## Parameters

- `readOnlyBuffer`: The read-only buffer to copy from.


---

*[View on Apple Developer](https://developer.apple.com/documentation/avfaudio/avaudiocompressedbuffer/init(copying:)-6ztfu)*