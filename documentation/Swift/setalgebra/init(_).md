# init(_:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer  
**Required**: Yes

Creates a new set from a finite sequence of items.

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
init<S>(_ sequence: S) where S : Sequence, Self.Element == S.Element
```

## Discussion

Use this initializer to create a new set from an existing sequence, like an array or a range:

```swift
let validIndices = Set(0..<7).subtracting([2, 4, 5])
print(validIndices)
// Prints "[6, 0, 1, 3]"
```

## Parameters

- `sequence`: The elements to use as members of the new set.

## Default Implementations

### SetAlgebra Implementations
- [init<S>(S)](./init%28_%29-5ink1.md)
  Creates a new set from a finite sequence of items.
- [init<C>(C)](./init%28_%29-5untc.md)
  Creates a set containing the elements of a C++ container.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/setalgebra/init(_:))*