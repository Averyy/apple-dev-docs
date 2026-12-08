# groupForURL:resultBlock:failureBlock:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns an assets group in the result block for a URL previously retrieved from an `ALAssetsGroup` object.

## Declaration

```objc
- (void) groupForURL:(NSURL *) groupURL resultBlock:(ALAssetsLibraryGroupResultBlock) resultBlock failureBlock:(ALAssetsLibraryAccessFailureBlock) failureBlock;
```

## Discussion

This method is asynchronous: it returns immediately. You should perform whatever work you want with the assets group in `resultBlock`.

This method is asynchronous. When the assets group is requested, the user may be asked to confirm the application’s access to the data; the method, though, returns immediately. You should perform whatever work you want with the asset group in `resultBlock`.

If the user denies access to the application, or if no application is allowed to access the data, or if the data is currently unavailable, the failure block is called.

## Parameters

- `groupURL`: The URL for an `ALAssetsGroup` object.
- `resultBlock`: The block invoked after the access operation completes.

  For a description of the block, see [`ALAssetsLibraryAccessFailureBlock`](../alassetslibraryaccessfailureblock.md).
- `failureBlock`: The block to invoke if the access operation fails—for example, if the user denies access to the application.

  For a description of the block, see [`ALAssetsGroupFaces`](../alassetsgroupfaces.md).

## See Also

### Managing asset groups
- [- addAssetsGroupAlbumWithName:resultBlock:failureBlock:](./addassetsgroupalbumwithname_resultblock_failureblock_.md)
  Adds a new assets group to the library.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetslibrary/groupforurl:resultblock:failureblock:)*