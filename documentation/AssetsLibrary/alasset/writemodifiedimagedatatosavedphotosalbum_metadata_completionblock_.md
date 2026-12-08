# writeModifiedImageDataToSavedPhotosAlbum:metadata:completionBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Saves image data to the Saved Photos album.

## Declaration

```objc
- (void) writeModifiedImageDataToSavedPhotosAlbum:(NSData *) imageData metadata:(NSDictionary *) metadata completionBlock:(ALAssetsLibraryWriteImageCompletionBlock) completionBlock;
```

## Discussion

> ❗ **Important**:  You can call this method from synchronous code using a completion handler, as shown on this page, or you can call it as an asynchronous method that has the following declaration:
>
> ```swift
> func writeModifiedImageData(toSavedPhotosAlbum imageData: Data!, metadata: [AnyHashable : Any]!) async throws -> URL?
> ```
>
> For information about concurrency and asynchronous code in Swift, see [Calling Objective-C APIs Asynchronously](../../Swift/calling-objective-c-apis-asynchronously.md).

This method saves `imageData` to the saved photos album as a new asset that is considered a modified version of the receiver.

## Parameters

- `imageData`: Image data for the asset.
- `metadata`: Metadata for the image.
- `completionBlock`: The block invoked after the save operation completes.

## See Also

### Saving to the Saved Photos album
- [- writeModifiedVideoAtPathToSavedPhotosAlbum:completionBlock:](./writemodifiedvideoatpathtosavedphotosalbum_completionblock_.md)
  Saves the video at a specified path to the Saved Photos album.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/writemodifiedimagedatatosavedphotosalbum:metadata:completionblock:)*