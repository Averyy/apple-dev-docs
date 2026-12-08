# writeImageDataToSavedPhotosAlbum:metadata:completionBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Writes given image data and metadata to the Photos Album.

## Declaration

```objc
- (void) writeImageDataToSavedPhotosAlbum:(NSData *) imageData metadata:(NSDictionary *) metadata completionBlock:(ALAssetsLibraryWriteImageCompletionBlock) completionBlock;
```

## Discussion

> ❗ **Important**:  You can call this method from synchronous code using a completion handler, as shown on this page, or you can call it as an asynchronous method that has the following declaration:
>
> ```swift
> func writeImageData(toSavedPhotosAlbum imageData: Data!, metadata: [AnyHashable : Any]!) async throws -> URL?
> ```
>
> For information about concurrency and asynchronous code in Swift, see [Calling Objective-C APIs Asynchronously](../../Swift/calling-objective-c-apis-asynchronously.md).

If there is a conflict between the metadata in the image data and the metadata dictionary, the image data metadata values will be overwritten.

## Parameters

- `imageData`: Data for the image to add to the album.
- `metadata`: The metadata to associate with the image.
- `completionBlock`: The block invoked after the save operation completes.

  For a description of the block, see [`ALAssetsLibraryWriteImageCompletionBlock`](../alassetslibrarywriteimagecompletionblock.md).

## See Also

### Saving assets
- [- writeVideoAtPathToSavedPhotosAlbum:completionBlock:](./writevideoatpathtosavedphotosalbum_completionblock_.md)
  Saves a video identified by a given URL to the Saved Photos album.
- [- videoAtPathIsCompatibleWithSavedPhotosAlbum:](./videoatpathiscompatiblewithsavedphotosalbum_.md)
  Returns a Boolean value that indicates whether a video identified by a given URL is compatible with the Saved Photos album.
- [- writeImageToSavedPhotosAlbum:orientation:completionBlock:](./writeimagetosavedphotosalbum_orientation_completionblock_.md)
  Saves a given image to the Saved Photos album.
- [- writeImageToSavedPhotosAlbum:metadata:completionBlock:](./writeimagetosavedphotosalbum_metadata_completionblock_.md)
  Writes a given image and metadata to the Photos Album.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetslibrary/writeimagedatatosavedphotosalbum:metadata:completionblock:)*