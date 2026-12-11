# init(_:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer  
**Required**: Yes

Creates a new instance of a collection containing the elements of a sequence.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
init<S>(_ elements: S) where S : Sequence, Self.Element == S.Element
```

## Parameters

- `elements`: The sequence of elements for the new collection. `elements` must be finite.

## Default Implementations

### RangeReplaceableCollection Implementations
- [init<C>(C)](./init%28_%29-22529.md)
  Creates a collection containing the elements of a C++ container.
- [init<S>(S)](./init%28_%29-2c3y1.md)
  Creates a new instance of a collection containing the elements of a sequence.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/rangereplaceablecollection/init(_:))*