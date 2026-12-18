# init(_:)

**Framework**: Cxx  
**Kind**: init  
**Role**: Initializer

Creates a C++ vector containing the elements of a Swift Sequence.

## Declaration

```swift
init<S>(_ sequence: S) where S : Sequence, Self.Element == S.Element
```

## Discussion

This initializes the vector by copying every element of the sequence.

> **Complexity**: O(*n*), where *n* is the number of elements in the Swift sequence


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxvector/init(_:))*