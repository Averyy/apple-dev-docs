# requestThumbnailImageURLForPreferredSize:resultHandler:

**Framework**: PhotosUI  
**Kind**: method  
**Role**: Instance Method

Returns a thumbnail using the provided \c PHPickerThumbnailSize.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```objc
- (void) requestThumbnailImageURLForPreferredSize:(PHPickerThumbnailSize) preferredSize resultHandler:(void (^)(NSURL *url, NSError *error)) resultHandler;
```

## Parameters

- `preferredSize`: A size recommendation for the thumbnail.
- `resultHandler`: Completion handler which returns either the thumbnail URL or an error. On success \c url is non-nil and \c error is \c nil; on failure \c url is \c nil and \c error is non-nil. The file at the URL is removed when the handler returns, so copy it to keep it.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photosui/phpickerresult-c.class/requestthumbnailimageurlforpreferredsize:resulthandler:)*