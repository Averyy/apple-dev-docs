# init(_:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Create a new drawable queue.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
@MainActor
@preconcurrency init(_ descriptor: TextureResource.DrawableQueue.Descriptor) throws
```

## Parameters

- `descriptor`: A descriptor object that describes the texture to be created.

## See Also

### Creating a queue
- [TextureResource.DrawableQueue.Descriptor](./descriptor.md)
  Describes the texture managed by the drawable queue


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/textureresource/drawablequeue-swift.class/init(_:))*