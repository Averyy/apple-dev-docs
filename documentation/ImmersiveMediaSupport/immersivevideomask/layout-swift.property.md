# layout

**Framework**: Immersive Media Support  
**Kind**: property  
**Role**: Instance Property

The layout of this mask, see [`ImmersiveVideoMask.Layout`](./layout-swift.enum.md) for more details.

**Availability**:
- iOS 26.4+
- iPadOS 26.4+
- Mac Catalyst 26.4+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
var layout: ImmersiveVideoMask.Layout { get }
```

## See Also

### Instance Properties
- [var isInEquirectangularProjection: Bool](./isinequirectangularprojection.md)
  A Boolean value that indicates whether the generated mask texture is in equirectangular projection space. If `true`, the app renderer needs to transform vertices of the mesh to equirectangular projection space to generate UVs to access the mask texture.
- [var texture: any MTLTexture](./texture.md)
  The mask texture ready for rendering.


---

*[View on Apple Developer](https://developer.apple.com/documentation/immersivemediasupport/immersivevideomask/layout-swift.property)*