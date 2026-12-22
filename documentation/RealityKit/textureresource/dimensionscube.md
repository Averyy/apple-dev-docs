# TextureResource.DimensionsCube

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The dimensions of the cube texture.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
struct DimensionsCube
```

## Overview

This specifies the face size of the cube texture.

## Topics

### Creating the cube dimensions
- [static func dimensions(faceSize: Int) -> TextureResource.DimensionsCube](./dimensionscube/dimensions%28facesize%29.md)
  Specifies the dimensions of the cube texture.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Creating a cube texture resource
- [convenience(cubeFromEquirectangular:named:quality:faceSize:options:)](./init%28cubefromequirectangular,named,quality,facesize,options%29.md)
  Asynchronously creates a cube texture resource from an equirectangular image.
- [convenience(cubeFromImage:named:options:)](./init%28cubefromimage,named,options%29.md)
  Asynchronously creates a cube texture resource from a 2D image of cube faces.
- [static cube(slices:named:options:)](./cube%28slices,named,options%29.md)
  Asynchronously creates a cube texture resource from face images.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/textureresource/dimensionscube)*