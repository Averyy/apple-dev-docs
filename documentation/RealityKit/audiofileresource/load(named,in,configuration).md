# load(named:in:configuration:)

**Framework**: RealityKit  
**Kind**: method  
**Role**: Type Method

Loads an AudioFileResource synchronously.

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
@preconcurrency static func load(named name: String, in bundle: Bundle? = nil, configuration: AudioFileResource.Configuration = .init()) throws -> AudioFileResource
```

## Discussion

> ❗ **Important**: The name provided **must** be unique.

## See Also

### Loading audio from a bundle
- [convenience init(named: String, from: String, in: Bundle?) async throws](./init%28named,from,in%29.md)
  Initializes a preconfigured AudioFileResource asynchronously from a Reality Composer Pro project with the given `name` as the the prim-path of the AudioFile, and the `scene` as the name of the USD file name.
- [convenience init(named: String, in: Bundle?, configuration: AudioFileResource.Configuration) async throws](./init%28named,in,configuration%29.md)
  Initializes an AudioFileResource asynchronously.
- [static func load(named: String, from: String, in: Bundle?) throws -> AudioFileResource](./load%28named,from,in%29.md)
  Loads a preconfigured AudioFileResource from a Reality Composer Pro project with the given `name` as the the prim-path of the AudioFile, and the `scene` as the name of the USD file name.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audiofileresource/load(named:in:configuration:))*