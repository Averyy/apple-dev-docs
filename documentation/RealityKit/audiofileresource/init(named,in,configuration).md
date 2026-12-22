# init(named:in:configuration:)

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
@preconcurrency convenience init(named name: String, in bundle: Bundle? = nil, configuration: AudioFileResource.Configuration = .init()) async throws
```

## Discussion

> ❗ **Important**: The name provided **must** be unique.

## See Also

### Loading audio from a bundle
- [convenience init(named: String, from: String, in: Bundle?) async throws](./init%28named,from,in%29.md)
  Initializes a preconfigured AudioFileResource asynchronously from a Reality Composer Pro project with the given `name` as the the prim-path of the AudioFile, and the `scene` as the name of the USD file name.
- [static func load(named: String, from: String, in: Bundle?) throws -> AudioFileResource](./load%28named,from,in%29.md)
  Loads a preconfigured AudioFileResource from a Reality Composer Pro project with the given `name` as the the prim-path of the AudioFile, and the `scene` as the name of the USD file name.
- [static func load(named: String, in: Bundle?, configuration: AudioFileResource.Configuration) throws -> AudioFileResource](./load%28named,in,configuration%29.md)
  Loads an AudioFileResource synchronously.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/audiofileresource/init(named:in:configuration:))*