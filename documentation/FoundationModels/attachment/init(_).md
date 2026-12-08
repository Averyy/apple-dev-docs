# init(_:)

**Framework**: Foundation Models  
**Kind**: init  
**Role**: Initializer

Creates an attachment from data content.

**Availability**:
- iOS 27.2+
- iPadOS 27.2+
- Mac Catalyst 27.2+
- macOS 27.2+
- tvOS 27.2+
- visionOS 27.2+
- watchOS 27.2+

## Declaration

```swift
init(_ content: Content)
```

Available when `Content` conforms to `DataAttachmentRepresentable`.

## Parameters

- `content`: The content to attach.

## See Also

### Creating an attachment instance
- [init(_:orientation:)](./init%28_,orientation%29.md)
  Creates an attachment from a Core Graphics image.
- [init(imageURL: URL, orientation: CGImagePropertyOrientation?)](./init%28imageurl,orientation%29.md)
  Creates an attachment from a file URL pointing to an image.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/attachment/init(_:))*