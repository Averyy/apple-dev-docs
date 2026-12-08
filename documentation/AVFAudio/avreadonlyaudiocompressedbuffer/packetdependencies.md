# packetDependencies

**Framework**: AVFAudio  
**Kind**: property  
**Role**: Instance Property

Read-only access to packet dependencies.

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
var packetDependencies: Span<AudioStreamPacketDependencyDescription>? { get }
```

## Discussion

If the format doesn’t employ packet dependencies, this will be `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/avfaudio/avreadonlyaudiocompressedbuffer/packetdependencies)*