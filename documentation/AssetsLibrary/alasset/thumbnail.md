# thumbnail

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns a thumbnail representation of the asset.

## Declaration

```objc
- (CGImageRef) thumbnail;
```

## Return Value

A thumbnail representation of the asset.

## Discussion

The size of the thumbnail is the appropriate for the platform. The image is returned in the correct orientation (that is, “pointing up”—you shouldn’t have to rotate the image).

This method returns `NULL` for assets from a shared photo stream that are not yet available locally. If the asset becomes available in the future, an [`ALAssetsLibraryChangedNotification`](../alassetslibrarychangednotification.md) notification is posted.

## See Also

### Accessing representations
- [- defaultRepresentation](./defaultrepresentation.md)
  Returns an asset representation object for the default representation.
- [- representationForUTI:](./representationforuti_.md)
  Returns an asset representation object for a given representation UTI.
- [- aspectRatioThumbnail](./aspectratiothumbnail.md)
  Returns an aspect ratio thumbnail of the asset.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/thumbnail)*