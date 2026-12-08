# defaultRepresentation

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns an asset representation object for the default representation.

## Declaration

```objc
- (ALAssetRepresentation *) defaultRepresentation;
```

## Return Value

An asset representation object for the default representation.

## Discussion

This method returns `nil` for assets from a shared photo stream that are not yet available locally. If the asset becomes available in the future, an [`ALAssetsLibraryChangedNotification`](../alassetslibrarychangednotification.md) notification is posted.

## See Also

### Accessing representations
- [- representationForUTI:](./representationforuti_.md)
  Returns an asset representation object for a given representation UTI.
- [- thumbnail](./thumbnail.md)
  Returns a thumbnail representation of the asset.
- [- aspectRatioThumbnail](./aspectratiothumbnail.md)
  Returns an aspect ratio thumbnail of the asset.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alasset/defaultrepresentation)*