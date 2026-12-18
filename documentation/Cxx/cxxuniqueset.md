# CxxUniqueSet

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

A C++ type that represents a set of unique values.

## Declaration

```swift
protocol CxxUniqueSet<Element> : CxxSet where Self.InsertionResult : CxxPair, Self.RawMutableIterator == Self.InsertionResult.First, Self.InsertionResult.Second == Bool
```

## Overview

C++ standard library types such as `std::set` and `std::unordered_set` conform to this protocol.

## Topics

### Associated Types
- [associatedtype InsertionResult](./cxxuniqueset/insertionresult.md)
### Instance Methods
- [func insert(Self.Element) -> (inserted: Bool, memberAfterInsert: Self.Element)](./cxxuniqueset/insert%28_%29.md)
  Inserts the given element in the set if it is not already present.
- [func remove(Self.Element) -> Self.Element?](./cxxuniqueset/remove%28_%29.md)
  Removes the given element from the set.

## Relationships

### Inherits From
- [CxxSet](./cxxset.md)
- [ExpressibleByArrayLiteral](../Swift/expressiblebyarrayliteral.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxuniqueset)*