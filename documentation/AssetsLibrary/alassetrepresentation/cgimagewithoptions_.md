# CGImageWithOptions:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns a full resolution CGImage of the representation.

## Declaration

```objc
- (CGImageRef) CGImageWithOptions:(NSDictionary *) options;
```

## Return Value

A full resolution CGImage of the representation.

## Discussion

This method provides a convenient way to obtain a CGImage representation of an asset. This method returns the biggest, best representation available.

> **Note**:  In iOS 8 and later, use the Photos framework to access different versions and sizes of a photo asset. See [`PHImageManager`](../../Photos/phimagemanager.md).

## Parameters

- `options`: A dictionary of options as described for [`CGImageSourceCreateWithData(_:_:)`](../../ImageIO/cgimagesourcecreatewithdata%28_,_%29.md) or [`CGImageSourceCreateWithURL(_:_:)`](../../ImageIO/cgimagesourcecreatewithurl%28_,_%29.md).

## See Also

### Getting image representations
- [- fullResolutionImage](./fullresolutionimage.md)
  Returns a CGImage representation of the asset.
- [- fullScreenImage](./fullscreenimage.md)
  Returns a CGImage of the representation that is appropriate for displaying full screen.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetrepresentation/cgimagewithoptions:)*