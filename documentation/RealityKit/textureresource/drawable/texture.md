# texture

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

A Metal texture object that contains the drawable’s contents.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 26.0+
- visionOS

## Declaration

```swift
var texture: any MTLTexture { get }
```

## See Also

### Working with a drawable
- [var drawableQueue: TextureResource.DrawableQueue](./drawablequeue.md)
  The DrawableQueue that this Drawable is owned by
- [func present()](./present%28%29.md)
  Presents the updated texture to the renderer as soon as possible.
- [func presentOnSceneUpdate()](./presentonsceneupdate%28%29.md)
  Presents the updated texture to the renderer atomically with the current scene update.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/textureresource/drawable/texture)*