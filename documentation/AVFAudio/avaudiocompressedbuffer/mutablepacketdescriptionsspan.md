# mutablePacketDescriptionsSpan

**Framework**: AVFAudio  
**Kind**: property  
**Role**: Instance Property

Mutable access to packet descriptions.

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
var mutablePacketDescriptionsSpan: MutableSpan<AudioStreamPacketDescription>? { get }
```

## Discussion

For variable bytes-per-packet formats, each packet has an associated description containing its offset and size within the buffer.

> ⚠️ **Warning**: This property cannot enforce exclusivity at compile time because `AVAudioCompressedBuffer` is an Objective-C class. The caller must ensure they don’t create overlapping mutable views to the same memory.

> **Note**: Provides access to the entire buffer (up to `packetCapacity`). Returns `nil` for constant bytes-per-packet formats.


---

*[View on Apple Developer](https://developer.apple.com/documentation/avfaudio/avaudiocompressedbuffer/mutablepacketdescriptionsspan)*