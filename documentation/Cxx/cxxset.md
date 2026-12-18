# CxxSet

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

A C++ type that represents a set of values, which might be repeating.

## Declaration

```swift
protocol CxxSet<Element> : ExpressibleByArrayLiteral
```

## Overview

C++ standard library types such as `std::set`, `std::unordered_set` and `std::multiset` conform to this protocol.

> **See Also**: `CxxUniqueSet`

## Topics

### Associated Types
- [associatedtype Element](./cxxset/element.md)
- [associatedtype InsertionResult](./cxxset/insertionresult.md)
- [associatedtype RawIterator : UnsafeCxxInputIterator](./cxxset/rawiterator.md)
- [associatedtype RawMutableIterator : UnsafeCxxInputIterator](./cxxset/rawmutableiterator.md)
- [associatedtype Size : BinaryInteger](./cxxset/size.md)
### Initializers
- [init()](./cxxset/init%28%29.md)
- [init<S>(S)](./cxxset/init%28_%29.md)
  Creates a C++ set containing the elements of a Swift Sequence.
### Instance Methods
- [func contains(Self.Element) -> Bool](./cxxset/contains%28_%29.md)
  Returns a Boolean value that indicates whether the given element exists in the set.
- [func count(Self.Element) -> Self.Size](./cxxset/count%28_%29.md)

## Relationships

### Inherits From
- [ExpressibleByArrayLiteral](../Swift/expressiblebyarrayliteral.md)
### Inherited By
- [CxxUniqueSet](./cxxuniqueset.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxset)*