# view(as:)

**Framework**: Core AI  
**Kind**: method  
**Role**: Instance Method

Returns a read-only, typed view of this array’s elements.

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
func view<T>(as type: T.Type = T.self) -> NDArray.View<T> where T : BitwiseCopyable
```

## Mentions

- [Accessing multidimensional array data](../accessing-multidimensional-array-data.md)

## Return Value

A read-only view of the array’s elements.

## Parameters

- `type`: The Swift type that corresponds to this array’s [`scalarType`](./scalartype-swift.property.md). For example, pass `Int32.self` for an array with scalar type `.int32`.

## See Also

### Accessing elements
- [func mutableView<T>(as: T.Type) -> NDArray.MutableView<T>](./mutableview%28as%29.md)
  Returns a mutable, typed view of this array’s elements.
- [func rawView() -> NDArray.RawView](./rawview%28%29.md)
  Returns a read-only, raw view of this array’s storage.
- [func mutableRawView() -> NDArray.MutableRawView](./mutablerawview%28%29.md)
  Returns a mutable, raw view of this array’s storage.


---

*[View on Apple Developer](https://developer.apple.com/documentation/coreai/ndarray/view(as:))*