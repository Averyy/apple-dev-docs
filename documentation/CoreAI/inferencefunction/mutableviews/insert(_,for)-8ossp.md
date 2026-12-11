# insert(_:for:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Instance Method

Insert the mutable view to be used as the ndArray value named `name`.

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
mutating func insert<Element>(_ mutableView: consuming NDArray.MutableView<Element>, for name: String) where Element : BitwiseCopyable
```

## Parameters

- `mutableView`: A mutable view of the ndArray to be used as the value.
- `name`: The name of the value that this view should be used for.

## See Also

### Adding views
- [func insert(inout some InferenceValue.MutableViewRepresentable & ~Copyable, for: String)](./insert%28_,for%29-1b2yx.md)
  Insert a new value to the output views.
- [func insert(consuming NDArray.MutableRawView, for: String)](./insert%28_,for%29-9ixpc.md)
  Insert the mutable view for the value named `name`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews/insert(_:for:)-8ossp)*