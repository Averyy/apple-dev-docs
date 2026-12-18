# CxxVector

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

A C++ type that represents a vector of values.

## Declaration

```swift
protocol CxxVector<Element> : ExpressibleByArrayLiteral
```

## Overview

C++ standard library type `std::vector` conforms to this protocol.

## Topics

### Associated Types
- [associatedtype Element](./cxxvector/element.md)
- [associatedtype RawIterator : UnsafeCxxRandomAccessIterator](./cxxvector/rawiterator.md)
- [associatedtype Size : BinaryInteger](./cxxvector/size.md)
### Initializers
- [init()](./cxxvector/init%28%29.md)
- [init<S>(S)](./cxxvector/init%28_%29.md)
  Creates a C++ vector containing the elements of a Swift Sequence.
### Instance Properties
- [var span: Span<Self.Element>](./cxxvector/span.md)
### Instance Methods
- [func push_back(Self.Element)](./cxxvector/push_back%28_%29.md)
- [func size() -> Self.Size](./cxxvector/size%28%29.md)

## Relationships

### Inherits From
- [ExpressibleByArrayLiteral](../Swift/expressiblebyarrayliteral.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxvector)*