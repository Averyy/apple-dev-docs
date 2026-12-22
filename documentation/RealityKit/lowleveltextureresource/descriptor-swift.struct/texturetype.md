# textureType

**Framework**: RealityKit  
**Kind**: property  
**Role**: Instance Property

The dimension and arrangement of texture image data.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+

## Declaration

```swift
var textureType: MTLTextureType { get set }
```

## Discussion

Corresponds to `MTLTextureDescriptor.textureType`.

## See Also

### Describing the texture
- [var pixelFormat: MTLPixelFormat](./pixelformat.md)
  The size and bit layout of all pixels in the texture.
- [var width: Int](./width.md)
  The width of the texture image for the base mipmap level, in pixels.
- [var height: Int](./height.md)
  The height of the texture image for the base mipmap level, in pixels.
- [var depth: Int](./depth.md)
  The depth of the texture image for the base mipmap level, in pixels.
- [var mipmapLevelCount: Int](./mipmaplevelcount.md)
  The number of mipmap levels for the texture.
- [var arrayLength: Int](./arraylength.md)
  The number of array elements for this texture.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/lowleveltextureresource/descriptor-swift.struct/texturetype)*