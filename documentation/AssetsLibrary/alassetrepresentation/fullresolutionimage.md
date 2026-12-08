# fullResolutionImage

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns a CGImage representation of the asset.

## Declaration

```objc
- (CGImageRef) fullResolutionImage;
```

## Return Value

A `CGImage` representation of the asset, or `NULL` if a CGImage representation could not be generated.

## Discussion

This method returns the biggest, best representation available.

To create a correctly-rotated UIImage object from the CGImage, you use [`imageWithCGImage:scale:orientation:`](../../UIKit/uiimage/imagewithcgimage_scale_orientation_.md) or [`init(cgImage:scale:orientation:)`](../../UIKit/uiimage/init%28cgimage,scale,orientation%29-2ouhh.md), passing the values of [`orientation`](./orientation.md) and [`scale`](./scale.md).

> **Note**:  In iOS 8 and later, use the Photos framework to access different versions and sizes of a photo asset. See [`PHImageManager`](../../Photos/phimagemanager.md).

## See Also

### Getting image representations
- [- CGImageWithOptions:](./cgimagewithoptions_.md)
  Returns a full resolution CGImage of the representation.
- [- fullScreenImage](./fullscreenimage.md)
  Returns a CGImage of the representation that is appropriate for displaying full screen.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetrepresentation/fullresolutionimage)*