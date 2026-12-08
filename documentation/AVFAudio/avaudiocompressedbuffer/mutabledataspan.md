# mutableDataSpan

**Framework**: AVFAudio  
**Kind**: property  
**Role**: Instance Property

Mutable access to the compressed audio data.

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
var mutableDataSpan: MutableRawSpan { get }
```

## Discussion

The `MutableRawSpan` is tied to the lifetime of this buffer and provides safe mutable access to the raw compressed bytes.

> ⚠️ **Warning**: This property cannot enforce exclusivity at compile time because `AVAudioCompressedBuffer` is an Objective-C class. The caller must ensure they don’t create overlapping mutable views to the same memory.

> **Note**: Provides access to the entire buffer (up to `byteCapacity`).


---

*[View on Apple Developer](https://developer.apple.com/documentation/avfaudio/avaudiocompressedbuffer/mutabledataspan)*