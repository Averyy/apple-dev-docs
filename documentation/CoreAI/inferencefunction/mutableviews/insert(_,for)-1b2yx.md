# insert(_:for:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Instance Method

Insert a new value to the output views.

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
mutating func insert(_ value: inout some InferenceValue.MutableViewRepresentable & ~Copyable, for name: String)
```

## Parameters

- `value`: The value which will be updated in-place.
- `name`: The name of the value that this view should be used for.

## See Also

### Adding views
- [func insert<Element>(consuming NDArray.MutableView<Element>, for: String)](./insert%28_,for%29-8ossp.md)
  Insert the mutable view to be used as the ndArray value named `name`.
- [func insert(consuming NDArray.MutableRawView, for: String)](./insert%28_,for%29-9ixpc.md)
  Insert the mutable view for the value named `name`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews/insert(_:for:)-1b2yx)*