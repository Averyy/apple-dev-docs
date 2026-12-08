# minimumSelectionLimit

**Framework**: PhotosUI  
**Kind**: property  
**Role**: Instance Property

The minimum number of assets that should be selected for some action. Default is `nil`.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- visionOS 27.3+

## Declaration

```swift
var minimumSelectionLimit: Int? { get set }
```

## Discussion

Setting `minimumSelectionLimit` to `nil` means 1 without preselection and 0 with preselection.


---

*[View on Apple Developer](https://developer.apple.com/documentation/photosui/phpickerconfiguration-swift.struct/minimumselectionlimit)*