# TextureResource.Dimensions3D

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The dimensions of the 3D texture.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
struct Dimensions3D
```

## Overview

This specifies the width, height, and depth of the 3D texture

## Topics

### Creating the 3D dimensions
- [static func dimensions(width: Int, height: Int, depth: Int) -> TextureResource.Dimensions3D](./dimensions3d/dimensions%28width,height,depth%29.md)
  Specifies the dimensions of the 3D texture.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Creating a 3D texture resource
- [static texture3D(slices:named:options:)](./texture3d%28slices,named,options%29.md)
  Asynchronously creates a 3D texture by generating it from images.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/textureresource/dimensions3d)*