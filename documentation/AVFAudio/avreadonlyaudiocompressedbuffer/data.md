# data

**Framework**: AVFAudio  
**Kind**: property  
**Role**: Instance Property

Read-only access to the compressed audio data.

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
var data: RawSpan { get }
```

## Discussion

The `RawSpan` is tied to the lifetime of this buffer and provides safe access to the raw compressed bytes.

> **Note**: The span contains `byteLength` bytes of valid data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/avfaudio/avreadonlyaudiocompressedbuffer/data)*