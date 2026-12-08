# videoAtPathIsCompatibleWithSavedPhotosAlbum:

**Framework**: Assets Library  
**Kind**: method  
**Role**: Instance Method

Returns a Boolean value that indicates whether a video identified by a given URL is compatible with the Saved Photos album.

## Declaration

```objc
- (BOOL) videoAtPathIsCompatibleWithSavedPhotosAlbum:(NSURL *) videoPathURL;
```

## Return Value

[`true`](../../Swift/true.md) if the video identified by `videoPathURL` is compatible with the Saved Photos album, otherwise [`false`](../../Swift/false.md).

## Discussion

This method returns the same value as [`UIVideoAtPathIsCompatibleWithSavedPhotosAlbum(_:)`](../../UIKit/uivideoatpathiscompatiblewithsavedphotosalbum%28_%29.md) would for the same URL.

## Parameters

- `videoPathURL`: An URL that points to a video file.

## See Also

### Saving assets
- [- writeVideoAtPathToSavedPhotosAlbum:completionBlock:](./writevideoatpathtosavedphotosalbum_completionblock_.md)
  Saves a video identified by a given URL to the Saved Photos album.
- [- writeImageToSavedPhotosAlbum:orientation:completionBlock:](./writeimagetosavedphotosalbum_orientation_completionblock_.md)
  Saves a given image to the Saved Photos album.
- [- writeImageDataToSavedPhotosAlbum:metadata:completionBlock:](./writeimagedatatosavedphotosalbum_metadata_completionblock_.md)
  Writes given image data and metadata to the Photos Album.
- [- writeImageToSavedPhotosAlbum:metadata:completionBlock:](./writeimagetosavedphotosalbum_metadata_completionblock_.md)
  Writes a given image and metadata to the Photos Album.


---

*[View on Apple Developer](https://developer.apple.com/documentation/assetslibrary/alassetslibrary/videoatpathiscompatiblewithsavedphotosalbum:)*