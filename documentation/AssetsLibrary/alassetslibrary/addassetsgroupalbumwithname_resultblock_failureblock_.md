# addAssetsGroupAlbumWithName:resultBlock:failureBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Adds a new assets group to the library.

## Declaration

```objc
- (void) addAssetsGroupAlbumWithName:(NSString *) name resultBlock:(ALAssetsLibraryGroupResultBlock) resultBlock failureBlock:(ALAssetsLibraryAccessFailureBlock) failureBlock;
```

## Discussion

The name of the new asset group is `name`, its type is [`ALAssetsGroupAlbum`](../alassetsgroupalbum.md), and the [`editable`](../alassetsgroup/editable.md) property is [`true`](../../Swift/true.md).

This method is asynchronous. When the assets group is added, the user may be asked to confirm the application’s access to the data; the method, though, returns immediately. You should perform whatever work you want with the group in `resultBlock`.

If the user denies access to the application, or if no application is allowed to access the data, or if the data is currently unavailable, the failure block is called.

## Parameters

- `name`: The name for the new group.

  If `name` conflicts with another assets group with the same name, then the group is not created and `resultBlock` returns a `nil` group.
- `resultBlock`: The block invoked after the add operation completes.

  For a description of the block, see [`ALAssetsLibraryAccessFailureBlock`](../alassetslibraryaccessfailureblock.md).
- `failureBlock`: The block to invoke if the add operation fails—for example, if the user denies access to the application.

  For a description of the block, see [`ALAssetsGroupFaces`](../alassetsgroupfaces.md).

## See Also

### Managing asset groups
- [- groupForURL:resultBlock:failureBlock:](./groupforurl_resultblock_failureblock_.md)
  Returns an assets group in the result block for a URL previously retrieved from an `ALAssetsGroup` object.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetslibrary/addassetsgroupalbumwithname:resultblock:failureblock:)*