# subscript(_:)

**Framework**: Swift  
**Kind**: subscript  
**Role**: Instance Subscript  
**Required**: Yes

Accesses the element at the specified position.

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
override subscript(position: Self.Index) -> Self.Element { get }
```

## Overview

The following example accesses an element of an array through its subscript to print its value:

```swift
var streets = ["Adams", "Bryant", "Channing", "Douglas", "Evarts"]
print(streets[1])
// Prints "Bryant"
```

You can subscript a collection with any valid index other than the collection’s end index. The end index refers to the position one past the last element of a collection, so it doesn’t correspond with an element.

> **Complexity**: O(1)

## Parameters

- `position`: The position of the element to access. `position` must be a valid index of the collection that is not equal to the `endIndex` property.

## Default Implementations

### CxxMutableRandomAccessCollection Implementations
- [subscript(Int) -> Self.Element](../../Cxx/cxxmutablerandomaccesscollection/subscript%28_%29.md)
  A C++ implementation of the subscript might be more performant. This overload should only be used if the C++ type does not define `operator[]`.
### CxxRandomAccessCollection Implementations
- [subscript(Int) -> Self.Element](../../Cxx/cxxrandomaccesscollection/subscript%28_%29.md)
  A C++ implementation of the subscript might be more performant. This overload should only be used if the C++ type does not define `operator[]`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/bidirectionalcollection/subscript(_:)-5tj5)*