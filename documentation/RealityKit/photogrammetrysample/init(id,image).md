# init(id:image:)

**Framework**: RealityKit  
**Kind**: init  
**Role**: Initializer

Creates a new sample.

**Availability**:
- iOS 17.0+
- iPadOS 17.0+
- Mac Catalyst 15.0+
- macOS 12.0+

## Declaration

```swift
init(id: Int, image: CVPixelBuffer)
```

## Parameters

- `id`: A unique identifier for the sample.  This `id` *must* be in the domain [0, 2147483647].
- `image`: The image data in one of the following formats:

  - [`kCVPixelFormatType_32BGRA`](../../CoreVideo/kcvpixelformattype_32bgra.md)

    - [`kCVPixelFormatType_32ARGB`](../../CoreVideo/kcvpixelformattype_32argb.md)

## See Also

### Creating a sample
- [init(contentsOf:)](./init%28contentsof%29.md)
  Asynchronously loads the image file located at URL into a `PhotogrammetrySample` with as many data fields populated as can be found in the target file.  HEIC images captured with the `ObjectCaptureSession` will contain more advanced data fields beyond just the image.  Which properties are populated depends on how the images were captured. The `id` of the sample will be automatically created to be unique to the current process. Throws:  If `url` does not point to a file URL or there is a problem  loading `url`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/realitykit/photogrammetrysample/init(id:image:))*