# packetDescriptionsSpan

**Framework**: AVFAudio  
**Kind**: property  
**Role**: Instance Property

Read-only access to packet descriptions.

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
var packetDescriptionsSpan: Span<AudioStreamPacketDescription>? { get }
```

## Discussion

For variable bytes-per-packet formats, each packet has an associated description containing its offset and size within the buffer.

> ⚠️ **Warning**: This property cannot enforce exclusivity at compile time because `AVAudioCompressedBuffer` is an Objective-C class. The caller must ensure proper synchronization when accessing the buffer concurrently or when the buffer might be modified.

> **Note**: Provides access to valid data only (up to `packetCount`). Returns `nil` for constant bytes-per-packet formats.


---

*[View on Apple Developer](https://developer.apple.com/documentation/avfaudio/avaudiocompressedbuffer/packetdescriptionsspan)*