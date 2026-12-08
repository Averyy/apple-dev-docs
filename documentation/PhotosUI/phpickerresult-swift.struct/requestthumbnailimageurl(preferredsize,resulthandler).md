# requestThumbnailImageURL(preferredSize:resultHandler:)

**Framework**: PhotosUI  
**Kind**: method  
**Role**: Instance Method

Returns a thumbnail using the provided `PHPickerThumbnailSize`.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
func requestThumbnailImageURL(preferredSize: PHPickerThumbnailSize, resultHandler: @escaping (Result<URL, any Error>) -> Void)
```

## Parameters

- `preferredSize`: A size recommendation for the thumbnail.
- `resultHandler`: Completion handler which returns the thumbnail URL or an error. The file is removed when the handler returns.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photosui/phpickerresult-swift.struct/requestthumbnailimageurl(preferredsize:resulthandler:))*