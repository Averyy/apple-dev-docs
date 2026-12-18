# subscript(_:)

**Framework**: Swift  
**Kind**: subscript  
**Role**: Instance Subscript  
**Required**: Yes

Accesses a contiguous subrange of the collection’s elements.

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
subscript(bounds: Range<Self.Index>) -> Self.SubSequence { get }
```

## Overview

For example, using a `PartialRangeFrom` range expression with an array accesses the subrange from the start of the range expression until the end of the array.

```swift
let streets = ["Adams", "Bryant", "Channing", "Douglas", "Evarts"]
let streetsSlice = streets[2..<5]
print(streetsSlice)
// ["Channing", "Douglas", "Evarts"]
```

The accessed slice uses the same indices for the same elements as the original collection. This example searches `streetsSlice` for one of the strings in the slice, and then uses that index in the original array.

```swift
let index = streetsSlice.firstIndex(of: "Evarts")!    // 4
print(streets[index])
// "Evarts"
```

Always use the slice’s `startIndex` property instead of assuming that its indices start at a particular value. Attempting to access an element by using an index outside the bounds of the slice may result in a runtime error, even if that index is valid for the original collection.

```swift
print(streetsSlice.startIndex)
// 2
print(streetsSlice[2])
// "Channing"

print(streetsSlice[0])
// error: Index out of bounds
```

> **Complexity**: O(1)

## Parameters

- `bounds`: A range of the collection’s indices. The bounds of the range must be valid indices of the collection.

## Default Implementations

### Collection Implementations
- [subscript<R>(R) -> Self.SubSequence](./subscript%28_%29-2ew5d.md)
  Accesses the contiguous subrange of the collection’s elements specified by a range expression.
- [subscript(UnboundedRange) -> Self.SubSequence](./subscript%28_%29-593m9.md)
- [subscript(RangeSet<Self.Index>) -> DiscontiguousSlice<Self>](./subscript%28_%29-6dbv1.md)
  Accesses a view of this collection with the elements at the given indices.
- [subscript(Range<Self.Index>) -> Slice<Self>](./subscript%28_%29-6nizk.md)
  Accesses a contiguous subrange of the collection’s elements.
### CxxMutableRandomAccessCollection Implementations
- [subscript(Int) -> Self.Element](../../Cxx/cxxmutablerandomaccesscollection/subscript%28_%29.md)
  A C++ implementation of the subscript might be more performant. This overload should only be used if the C++ type does not define `operator[]`.
### CxxRandomAccessCollection Implementations
- [subscript(Int) -> Self.Element](../../Cxx/cxxrandomaccesscollection/subscript%28_%29.md)
  A C++ implementation of the subscript might be more performant. This overload should only be used if the C++ type does not define `operator[]`.
### MutableCollection Implementations
- [subscript<R>(R) -> Self.SubSequence](../mutablecollection/subscript%28_%29-1wd4v.md)
- [subscript(Range<Self.Index>) -> Slice<Self>](../mutablecollection/subscript%28_%29-2qem1.md)
  Accesses a contiguous subrange of the collection’s elements.
- [subscript(UnboundedRange) -> Self.SubSequence](../mutablecollection/subscript%28_%29-37d4d.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/collection/subscript(_:)-1jxub)*