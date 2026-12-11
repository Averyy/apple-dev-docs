# init(_:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Creates a set containing the elements of a C++ container.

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
init<C>(_ elements: C) where C : CxxConvertibleToCollection, Self.Element == C.Element
```

## Discussion

This initializes the set by copying every element of the C++ container.

> **Complexity**: O(*n*), where *n* is the number of elements in the C++ container when each element is copied in O(1). Note that this might not be true for certain C++ types, e.g. those with a custom copy constructor that performs additional logic.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/setalgebra/init(_:)-5untc)*