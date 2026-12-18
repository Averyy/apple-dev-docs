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
override subscript(position: Self.Index) -> Self.Element { get set }
```

## Overview

For example, you can replace an element of an array by using its subscript.

```swift
var streets = ["Adams", "Bryant", "Channing", "Douglas", "Evarts"]
streets[1] = "Butler"
print(streets[1])
// Prints "Butler"
```

You can subscript a collection with any valid index other than the collection’s end index. The end index refers to the position one past the last element of a collection, so it doesn’t correspond with an element.

> **Complexity**: O(1)

## Parameters

- `position`: The position of the element to access. `position` must be a valid index of the collection that is not equal to the `endIndex` property.

## Default Implementations

### CxxMutableRandomAccessCollection Implementations
- [subscript(Int) -> Self.Element](../../Cxx/cxxmutablerandomaccesscollection/subscript%28_%29.md)
  A C++ implementation of the subscript might be more performant. This overload should only be used if the C++ type does not define `operator[]`.
### MutableCollection Implementations
- [subscript<R>(R) -> Self.SubSequence](./subscript%28_%29-1wd4v.md)
- [subscript(Range<Self.Index>) -> Slice<Self>](./subscript%28_%29-2qem1.md)
  Accesses a contiguous subrange of the collection’s elements.
- [subscript(UnboundedRange) -> Self.SubSequence](./subscript%28_%29-37d4d.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/mutablecollection/subscript(_:)-7tq68)*