# ALAssetsLibraryWriteImageCompletionBlock

**Framework**: Assets Library  
**Kind**: typealias  
**Role**: Type Alias

Signature for the block executed when [`writeImageToSavedPhotosAlbum:orientation:completionBlock:`](./alassetslibrary/writeimagetosavedphotosalbum_orientation_completionblock_.md) completes.

## Declaration

```c
typedef void (^)(NSURL *, NSError *) ALAssetsLibraryWriteImageCompletionBlock;
```

## Discussion

The block parameters are defined as follows:

- **assetURL**: An URL that identifies the saved image file.

If the image is not saved, `assetURL` is `nil`.

- **error**: If the image is not saved, an error object that describes the reason for failure, otherwise `nil`.

## See Also

### Constants
- [ALAssetsGroupType](./alassetsgrouptype.md)
  A bitfield to identify types of asset.
- [Types of asset](./types-of-asset.md)
  Constants to identify types of asset.
- [ALAssetOrientation](./alassetorientation.md)
  Constants to indicate the orientation of an asset.
- [ALAssetsLibraryGroupsEnumerationResultsBlock](./alassetslibrarygroupsenumerationresultsblock.md)
  Signature for the block executed when a match is found during enumeration using [`enumerateGroupsWithTypes:usingBlock:failureBlock:`](./alassetslibrary/enumerategroupswithtypes_usingblock_failureblock_.md).
- [ALAssetsLibraryAssetForURLResultBlock](./alassetslibraryassetforurlresultblock.md)
  Signature for the block executed if the user has granted access to the caller to access the data managed by the framework in [`assetForURL:resultBlock:failureBlock:`](./alassetslibrary/assetforurl_resultblock_failureblock_.md).
- [ALAssetsLibraryWriteVideoCompletionBlock](./alassetslibrarywritevideocompletionblock.md)
  Signature for the block executed when [`writeVideoAtPathToSavedPhotosAlbum:completionBlock:`](./alassetslibrary/writevideoatpathtosavedphotosalbum_completionblock_.md) completes.
- [ALAssetsLibraryAccessFailureBlock](./alassetslibraryaccessfailureblock.md)
  Signature for the block executed if the user does not grant access to the caller to access the data managed by the framework.
- [ALAssetsLibraryGroupResultBlock](./alassetslibrarygroupresultblock.md)
  Signature for the block executed if the user grants access to the caller to access the data managed by the framework..
- [ALAuthorizationStatus](./alauthorizationstatus.md)
  Constants to indicate authorization status.
- [Notification keys](./notification-keys.md)
  Keys used to get values from the user information dictionary of the [`ALAssetsLibraryChangedNotification`](./alassetslibrarychangednotification.md) notification.
- [Error domain](./error-domain.md)
  Constant for the AssetsLibrary domain.
- [Error codes](./error-codes.md)
  AssetsLibrary-related error codes


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetslibrarywriteimagecompletionblock)*