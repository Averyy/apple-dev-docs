# isAssetConvertible

**Framework**: Immersive Media Support  
**Kind**: property  
**Role**: Instance Property

A result Boolean value that indicates whether the asset can be converted to parametric immersive. If opt-out `computeFormatDescription` in the initializer, this Boolean indicates whether the asset is convertible.

**Availability**:
- iOS 26.4+
- iPadOS 26.4+
- Mac Catalyst 26.4+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
var isAssetConvertible: Bool { get }
```

## See Also

### Instance Properties
- [var requiredFormatDescription: CMFormatDescription?](./requiredformatdescription.md)
  A result format descriptor for overriding a mutable video track that’s used to convert the asset to parametric immersive asset. Use `replaceFormatDescription` to replace the format description on the `AVMutableMovieTrack`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/immersivemediasupport/parametricimmersiveassetinfo/isassetconvertible)*