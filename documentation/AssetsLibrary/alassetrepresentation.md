# ALAssetRepresentation

**Framework**: Assets Library  
**Kind**: class  
**Role**: Class

An `ALAssetRepresentation` object encapsulates one of the representations of a given [`ALAsset`](./alasset.md) object.

## Declaration

```objc
@interface ALAssetRepresentation : NSObject
```

## Overview

> ❗ **Important**:  The Assets Library framework is deprecated as of iOS 9.0. Instead, use the Photos framework instead, which in iOS 8.0 and later provides more features and better performance for working with a user’s photo library. For more information, see `Photos`.
>
> In the Photos framework, the [`PHAsset`](../Photos/phasset.md) and [`PHImageManager`](../Photos/phimagemanager.md) classes provide functionality for fetching an asset’s image or video data.

A given asset in the library may have more than one representation. For example, if a camera provides RAW and JPEG versions of an image, the resulting asset will have two representations—one for the RAW file and one for the JPEG file.

## Topics

### Getting image representations
- [- CGImageWithOptions:](./alassetrepresentation/cgimagewithoptions_.md)
  Returns a full resolution CGImage of the representation.
- [- fullResolutionImage](./alassetrepresentation/fullresolutionimage.md)
  Returns a CGImage representation of the asset.
- [- fullScreenImage](./alassetrepresentation/fullscreenimage.md)
  Returns a CGImage of the representation that is appropriate for displaying full screen.
### Getting image attributes
- [- orientation](./alassetrepresentation/orientation.md)
  Returns the representation’s orientation.
- [- scale](./alassetrepresentation/scale.md)
  Returns the representation’s scale.
- [- dimensions](./alassetrepresentation/dimensions.md)
  Returns the representation’s dimensions.
- [- filename](./alassetrepresentation/filename.md)
  Returns a string representing the filename of the representation on disk.
### Getting raw data
- [- size](./alassetrepresentation/size.md)
  Returns the size in bytes of the file for the representation.
- [- getBytes:fromOffset:length:error:](./alassetrepresentation/getbytes_fromoffset_length_error_.md)
  Copies a specified range of bytes into a given buffer.
### Getting metadata
- [- UTI](./alassetrepresentation/uti.md)
  Returns the representation’s UTI.
- [- metadata](./alassetrepresentation/metadata.md)
  Returns a dictionary of dictionaries of metadata for the representation.
### Getting a URL
- [- url](./alassetrepresentation/url.md)
  Returns a persistent URL uniquely identifying the representation.

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)

## See Also

### Classes
- [ALAsset](./alasset.md)
  An `ALAsset` object represents a photo or a video managed by the Photo application.
- [ALAssetsFilter](./alassetsfilter.md)
  `ALAssetsFilter` encapsulates filtering criteria to be used when retrieving assets from a group.
- [ALAssetsGroup](./alassetsgroup.md)
  An `ALAssetsGroup` object represents an ordered set of the assets managed by the Photos application. The order of the elements is the same as the user sees in the Photos application. An asset can belong to multiple assets groups.
- [ALAssetsLibrary](./alassetslibrary.md)
  An instance of `ALAssetsLibrary` provides access to the videos and photos that are under the control of the Photos application.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetrepresentation)*