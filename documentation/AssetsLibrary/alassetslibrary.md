# ALAssetsLibrary

**Framework**: Assets Library  
**Kind**: class  
**Role**: Class

An instance of `ALAssetsLibrary` provides access to the videos and photos that are under the control of the Photos application.

## Declaration

```objc
@interface ALAssetsLibrary : NSObject
```

## Overview

> ❗ **Important**:  The Assets Library framework is deprecated as of iOS 9.0. Instead, use the Photos framework instead, which in iOS 8.0 and later provides more features and better performance for working with a user’s photo library. For more information, see `Photos`.
>
> In the Photos framework, the [`PHPhotoLibrary`](../Photos/phphotolibrary.md) class manages access to and changes in the photo library, and class methods on the [`PHAsset`](../Photos/phasset.md) and [`PHCollection`](../Photos/phcollection.md) classes and related classes provide functionality for finding photo and video assets.

The library includes those that are in the Saved Photos album, those coming from iTunes, and those that were directly imported into the device. You use it to retrieve the list of all asset groups and to save images and videos into the Saved Photos album.

You create an instance of `ALAssetsLibrary` using `alloc` and `init`:

```objc
ALAssetsLibrary* library = [[ALAssetsLibrary alloc] init];
```

The lifetimes of objects you get back from a library instance are tied to the lifetime of the library instance.

Many of the methods declared by `ALAssetsLibrary` take blocks for failure and success as arguments. These methods are all asynchronous because the user may need to be asked to grant access to the data.

## Topics

### Accessing assets
- [+ authorizationStatus](./alassetslibrary/authorizationstatus.md)
  Returns photo data authorization status for this application.
### Managing notifications
- [+ disableSharedPhotoStreamsSupport](./alassetslibrary/disablesharedphotostreamssupport.md)
  Disables shared photo streams notifications and asset retrieval.
### Finding assets
- [- assetForURL:resultBlock:failureBlock:](./alassetslibrary/assetforurl_resultblock_failureblock_.md)
  Invokes a given block passing as a parameter an asset identified by a specified file URL.
### Enumerating assets
- [- enumerateGroupsWithTypes:usingBlock:failureBlock:](./alassetslibrary/enumerategroupswithtypes_usingblock_failureblock_.md)
  Invokes a given block passing as a parameter each of the asset groups that match the given asset group type.
### Saving assets
- [- writeVideoAtPathToSavedPhotosAlbum:completionBlock:](./alassetslibrary/writevideoatpathtosavedphotosalbum_completionblock_.md)
  Saves a video identified by a given URL to the Saved Photos album.
- [- videoAtPathIsCompatibleWithSavedPhotosAlbum:](./alassetslibrary/videoatpathiscompatiblewithsavedphotosalbum_.md)
  Returns a Boolean value that indicates whether a video identified by a given URL is compatible with the Saved Photos album.
- [- writeImageToSavedPhotosAlbum:orientation:completionBlock:](./alassetslibrary/writeimagetosavedphotosalbum_orientation_completionblock_.md)
  Saves a given image to the Saved Photos album.
- [- writeImageDataToSavedPhotosAlbum:metadata:completionBlock:](./alassetslibrary/writeimagedatatosavedphotosalbum_metadata_completionblock_.md)
  Writes given image data and metadata to the Photos Album.
- [- writeImageToSavedPhotosAlbum:metadata:completionBlock:](./alassetslibrary/writeimagetosavedphotosalbum_metadata_completionblock_.md)
  Writes a given image and metadata to the Photos Album.
### Managing asset groups
- [- addAssetsGroupAlbumWithName:resultBlock:failureBlock:](./alassetslibrary/addassetsgroupalbumwithname_resultblock_failureblock_.md)
  Adds a new assets group to the library.
- [- groupForURL:resultBlock:failureBlock:](./alassetslibrary/groupforurl_resultblock_failureblock_.md)
  Returns an assets group in the result block for a URL previously retrieved from an `ALAssetsGroup` object.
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
- [ALAuthorizationStatus](./alauthorizationstatus.md)
  Constants to indicate authorization status.
- [Notification keys](./notification-keys.md)
  Keys used to get values from the user information dictionary of the [`ALAssetsLibraryChangedNotification`](./alassetslibrarychangednotification.md) notification.
- [Error domain](./error-domain.md)
  Constant for the AssetsLibrary domain.
- [Error codes](./error-codes.md)
  AssetsLibrary-related error codes
### Notifications
- [ALAssetsLibraryChangedNotification](./alassetslibrarychangednotification.md)
  Sent when the contents of the assets library have changed from under the app that is using the data.

## Relationships

### Inherits From
- [NSObject](../ObjectiveC/nsobject-swift.class.md)

## See Also

### Classes
- [ALAsset](./alasset.md)
  An `ALAsset` object represents a photo or a video managed by the Photo application.
- [ALAssetRepresentation](./alassetrepresentation.md)
  An `ALAssetRepresentation` object encapsulates one of the representations of a given [`ALAsset`](./alasset.md) object.
- [ALAssetsFilter](./alassetsfilter.md)
  `ALAssetsFilter` encapsulates filtering criteria to be used when retrieving assets from a group.
- [ALAssetsGroup](./alassetsgroup.md)
  An `ALAssetsGroup` object represents an ordered set of the assets managed by the Photos application. The order of the elements is the same as the user sees in the Photos application. An asset can belong to multiple assets groups.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetslibrary)*