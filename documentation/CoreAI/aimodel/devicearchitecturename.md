# deviceArchitectureName

**Framework**: Core AI  
**Kind**: property  
**Role**: Type Property

The Core AI architecture name of the current device.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
static var deviceArchitectureName: String { get }
```

## Mentions

- [Compiling Core AI models ahead of time](../compiling-core-ai-models-ahead-of-time.md)

## Discussion

When compiling model assets ahead of time with `xcrun coreai-build compile`, the toolchain produces artifacts for specific device architectures. Use this property to discover which compiled asset matches the current device.

## See Also

### Inspecting a model
- [var bookmarkData: Data](./bookmarkdata.md)
  Create a bookmark for this AIModel’s cached specialized asset entry as serialized data.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/aimodel/devicearchitecturename)*