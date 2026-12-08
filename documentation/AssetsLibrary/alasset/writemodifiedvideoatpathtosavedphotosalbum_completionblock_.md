# writeModifiedVideoAtPathToSavedPhotosAlbum:completionBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Saves the video at a specified path to the Saved Photos album.

## Declaration

```objc
- (void) writeModifiedVideoAtPathToSavedPhotosAlbum:(NSURL *) videoPathURL completionBlock:(ALAssetsLibraryWriteVideoCompletionBlock) completionBlock;
```

## Discussion

> ❗ **Important**:  You can call this method from synchronous code using a completion handler, as shown on this page, or you can call it as an asynchronous method that has the following declaration:
>
> ```swift
> func writeModifiedVideoAtPath(toSavedPhotosAlbum videoPathURL: URL!) async throws -> URL?
> ```
>
> For information about concurrency and asynchronous code in Swift, see [Calling Objective-C APIs Asynchronously](../../Swift/calling-objective-c-apis-asynchronously.md).

This method saves the video at `videoPathURL` to the Saved Photos album as a new asset that is considered a modified version of the receiver.

## Parameters

- `videoPathURL`: An URL that specifies the location of video data.
- `completionBlock`: The block invoked after the save operation completes.

## See Also

### Saving to the Saved Photos album
- [- writeModifiedImageDataToSavedPhotosAlbum:metadata:completionBlock:](./writemodifiedimagedatatosavedphotosalbum_metadata_completionblock_.md)
  Saves image data to the Saved Photos album.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/writemodifiedvideoatpathtosavedphotosalbum:completionblock:)*