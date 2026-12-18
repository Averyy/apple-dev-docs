# CxxSequence

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

Use this protocol to conform custom C++ sequence types to Swift’s `Sequence` protocol like this:

## Declaration

```swift
protocol CxxSequence<Element> : CxxConvertibleToCollection, Sequence
```

## Overview

```swift
extension MyCxxSequenceType : CxxSequence {}
```

This requires the C++ sequence type to define const methods `begin()` and `end()` which return input iterators into the C++ sequence. The iterator types must conform to `UnsafeCxxInputIterator`.

## Topics

### Associated Types
- [associatedtype Element](./cxxsequence/element.md)
  A type representing the sequence’s elements.
- [associatedtype Iterator = CxxIterator<Self>](./cxxsequence/iterator.md)
  A type that provides the sequence’s iteration interface and encapsulates its iteration state.
- [associatedtype RawIterator](./cxxsequence/rawiterator.md)

## Relationships

### Inherits From
- [CxxConvertibleToCollection](./cxxconvertibletocollection.md)
- [Sequence](../Swift/sequence.md)
### Inherited By
- [CxxMutableRandomAccessCollection](./cxxmutablerandomaccesscollection.md)
- [CxxRandomAccessCollection](./cxxrandomaccesscollection.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxsequence)*