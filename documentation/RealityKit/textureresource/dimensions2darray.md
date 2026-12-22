# TextureResource.Dimensions2DArray

**Framework**: RealityKit  
**Kind**: struct  
**Role**: Structure

The dimensions of the 2D array texture.

**Availability**:
- iOS 18.0+
- iPadOS 18.0+
- Mac Catalyst 18.0+
- macOS 15.0+
- tvOS 26.0+
- visionOS 2.0+

## Declaration

```swift
struct Dimensions2DArray
```

## Overview

This specifies the width, height, and length of the 2D array texture.

## Topics

### Creating the 2D array dimensions
- [static func dimensions(width: Int, height: Int, length: Int) -> TextureResource.Dimensions2DArray](./dimensions2darray/dimensions%28width,height,length%29.md)
  Specifies the dimensions of the 2D array texture.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Creating a 2D array texture resource
- [static texture2DArray(slices:named:options:)](./texture2darray%28slices,named,options%29.md)
  Asynchronously creates a 2D texture array by generating it from images.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/textureresource/dimensions2darray)*