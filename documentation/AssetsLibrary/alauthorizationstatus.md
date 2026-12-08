# ALAuthorizationStatus

**Framework**: Assets Library  
**Kind**: enum  
**Role**: Enumeration

Constants to indicate authorization status.

## Declaration

```c
enum ALAuthorizationStatus : NSInteger;
```

## Topics

### Constants
- [ALAuthorizationStatusNotDetermined](./alauthorizationstatus/alauthorizationstatusnotdetermined.md)
  User has not yet made a choice with regards to this application.
- [ALAuthorizationStatusRestricted](./alauthorizationstatus/alauthorizationstatusrestricted.md)
  This application is not authorized to access photo data.
- [ALAuthorizationStatusDenied](./alauthorizationstatus/alauthorizationstatusdenied.md)
  User has explicitly denied this application access to photos data.
- [ALAuthorizationStatusAuthorized](./alauthorizationstatus/alauthorizationstatusauthorized.md)
  User has authorized this application to access photos data.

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
- [ALAssetsLibraryWriteImageCompletionBlock](./alassetslibrarywriteimagecompletionblock.md)
  Signature for the block executed when [`writeImageToSavedPhotosAlbum:orientation:completionBlock:`](./alassetslibrary/writeimagetosavedphotosalbum_orientation_completionblock_.md) completes.
- [ALAssetsLibraryWriteVideoCompletionBlock](./alassetslibrarywritevideocompletionblock.md)
  Signature for the block executed when [`writeVideoAtPathToSavedPhotosAlbum:completionBlock:`](./alassetslibrary/writevideoatpathtosavedphotosalbum_completionblock_.md) completes.
- [ALAssetsLibraryAccessFailureBlock](./alassetslibraryaccessfailureblock.md)
  Signature for the block executed if the user does not grant access to the caller to access the data managed by the framework.
- [ALAssetsLibraryGroupResultBlock](./alassetslibrarygroupresultblock.md)
  Signature for the block executed if the user grants access to the caller to access the data managed by the framework..
- [Notification keys](./notification-keys.md)
  Keys used to get values from the user information dictionary of the [`ALAssetsLibraryChangedNotification`](./alassetslibrarychangednotification.md) notification.
- [Error domain](./error-domain.md)
  Constant for the AssetsLibrary domain.
- [Error codes](./error-codes.md)
  AssetsLibrary-related error codes


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alauthorizationstatus)*