# setVideoAtPath:completionBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Replaces the video data in receiver with the video at a given URL.

## Declaration

```objc
- (void) setVideoAtPath:(NSURL *) videoPathURL completionBlock:(ALAssetsLibraryWriteVideoCompletionBlock) completionBlock;
```

## Discussion

> ❗ **Important**:  You can call this method from synchronous code using a completion handler, as shown on this page, or you can call it as an asynchronous method that has the following declaration:
>
> ```swift
> func setVideoAtPath(_ videoPathURL: URL!) async throws -> URL?
> ```
>
> For information about concurrency and asynchronous code in Swift, see [Calling Objective-C APIs Asynchronously](../../Swift/calling-objective-c-apis-asynchronously.md).

Before invoking this method, you should check the [`editable`](./editable.md) property of the asset to determine whether it is possible to replace the video data.

## Parameters

- `videoPathURL`: An URL that specifies the location of video data.
- `completionBlock`: The block invoked after the save operation completes.

  If the application is able to edit the asset, the completion block returns the same asset URL as the receiver, because a new asset is not created.

  If the application is not able to edit the asset, the completion blocks return a `nil` asset URL and an `ALAssetsLibraryWriteFailedError`.

## See Also

### Setting new image and video data
- [- setImageData:metadata:completionBlock:](./setimagedata_metadata_completionblock_.md)
  Replaces the image data in the receiver with given image data


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/setvideoatpath:completionblock:)*