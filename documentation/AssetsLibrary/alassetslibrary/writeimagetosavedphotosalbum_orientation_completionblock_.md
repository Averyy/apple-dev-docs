# writeImageToSavedPhotosAlbum:orientation:completionBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Saves a given image to the Saved Photos album.

## Declaration

```objc
- (void) writeImageToSavedPhotosAlbum:(CGImageRef) imageRef orientation:(ALAssetOrientation) orientation completionBlock:(ALAssetsLibraryWriteImageCompletionBlock) completionBlock;
```

## Discussion

> ❗ **Important**:  You can call this method from synchronous code using a completion handler, as shown on this page, or you can call it as an asynchronous method that has the following declaration:
>
> ```swift
> func writeImage(toSavedPhotosAlbum imageRef: CGImage!, orientation: ALAssetOrientation) async throws -> URL?
> ```
>
> For information about concurrency and asynchronous code in Swift, see [Calling Objective-C APIs Asynchronously](../../Swift/calling-objective-c-apis-asynchronously.md).

If you want to save a [`UIImage`](../../UIKit/uiimage.md) object, you can use the `UIImage` method [`cgImage`](../../UIKit/uiimage/cgimage.md) to get a `CGImageRef`, and cast the image’s [`imageOrientation`](../../UIKit/uiimage/imageorientation.md) to `ALAssetOrientation`.

## Parameters

- `imageRef`: The image to save to the Saved Photos album.
- `orientation`: The orientation at which to save the image.
- `completionBlock`: The block invoked after the save operation completes.

  For a description of the block, see [`ALAssetsLibraryWriteImageCompletionBlock`](../alassetslibrarywriteimagecompletionblock.md).

## See Also

### Saving assets
- [- writeVideoAtPathToSavedPhotosAlbum:completionBlock:](./writevideoatpathtosavedphotosalbum_completionblock_.md)
  Saves a video identified by a given URL to the Saved Photos album.
- [- videoAtPathIsCompatibleWithSavedPhotosAlbum:](./videoatpathiscompatiblewithsavedphotosalbum_.md)
  Returns a Boolean value that indicates whether a video identified by a given URL is compatible with the Saved Photos album.
- [- writeImageDataToSavedPhotosAlbum:metadata:completionBlock:](./writeimagedatatosavedphotosalbum_metadata_completionblock_.md)
  Writes given image data and metadata to the Photos Album.
- [- writeImageToSavedPhotosAlbum:metadata:completionBlock:](./writeimagetosavedphotosalbum_metadata_completionblock_.md)
  Writes a given image and metadata to the Photos Album.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetslibrary/writeimagetosavedphotosalbum:orientation:completionblock:)*