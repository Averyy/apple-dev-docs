# rawView

**Framework**: Core AI  
**Kind**: property  
**Role**: Instance Property

Returns a raw view over the same backing data

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
@export(implementation)
var rawView: NDArray.RawView { get }
```

Available when `Element` conforms to `BitwiseCopyable`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/view/rawview)*