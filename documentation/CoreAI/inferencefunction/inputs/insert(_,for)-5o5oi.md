# insert(_:for:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Instance Method

Inserts a typed array view as the input with the specified name.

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
mutating func insert<Element>(_ view: consuming NDArray.View<Element>, for inputName: String) where Element : BitwiseCopyable
```

## Parameters

- `view`: A typed view of the array to use as the input value.
- `inputName`: The name of the input to set.

## See Also

### Adding inputs
- [func insert(consuming NDArray.RawView, for: String)](./insert%28_,for%29-3eg32.md)
  Inserts a raw array view as the input with the specified name.
- [func insert(borrowing some InferenceValue.ViewRepresentable & ~Copyable, for: String)](./insert%28_,for%29-2htrp.md)
  Inserts a view of the value as the input with the specified name.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/inferencefunction/inputs/insert(_:for:)-5o5oi)*