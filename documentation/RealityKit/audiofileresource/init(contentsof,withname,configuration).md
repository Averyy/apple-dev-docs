# init(contentsOf:withName:configuration:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Initializes an AudioFileResource asynchronously.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 1.0+

## Declaration

```swift
@MainActor
@preconcurrency convenience init(contentsOf url: URL, withName resourceName: String? = nil, configuration: AudioFileResource.Configuration = .init()) async throws
```

## Discussion

> ❗ **Important**: The name provided **must** be unique.

## See Also

### Loading audio from a URL
- [static func load(contentsOf: URL, withName: String?, configuration: AudioFileResource.Configuration) throws -> AudioFileResource](./load%28contentsof,withname,configuration%29.md)
  Loads an AudioFileResource synchronously.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audiofileresource/init(contentsof:withname:configuration:))*