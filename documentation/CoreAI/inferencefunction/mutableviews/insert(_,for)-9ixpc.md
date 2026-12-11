# insert(_:for:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Instance Method

Insert the mutable view for the value named `name`.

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
mutating func insert(_ mutableRawView: consuming NDArray.MutableRawView, for name: String)
```

## Parameters

- `mutableRawView`: A mutable raw view of the ndArray to be used as the value.
- `name`: The name of the value that this view should be used for.

## See Also

### Adding views
- [func insert(inout some InferenceValue.MutableViewRepresentable & ~Copyable, for: String)](./insert%28_,for%29-1b2yx.md)
  Insert a new value to the output views.
- [func insert<Element>(consuming NDArray.MutableView<Element>, for: String)](./insert%28_,for%29-8ossp.md)
  Insert the mutable view to be used as the ndArray value named `name`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews/insert(_:for:)-9ixpc)*