# CxxIterable

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

Use this protocol to conform custom C++ sequence types to Swift’s `Iterable` protocol like this:

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
protocol CxxIterable<Element> : Iterable, ~Copyable, ~Escapable where Self.Failure == Never
```

## Overview

```swift
extension MyCxxSequenceType : CxxIterable {}
```

This requires the C++ sequence type to define const methods `begin()` and `end()` which return input iterators into the C++ sequence. The iterator types must conform to `UnsafeCxxInputIterator`.

## Topics

### Associated Types
- [associatedtype BorrowingIterator : ~Copyable, ~Escapable = CxxBorrowingIterator<Self>](./cxxiterable/borrowingiterator.md)
  A type that provides the sequence’s iteration interface and encapsulates its iteration state.
- [associatedtype Element : ~Copyable](./cxxiterable/element.md)
  A type representing the sequence’s elements.
- [associatedtype RawIterator : UnsafeCxxInputIterator](./cxxiterable/rawiterator.md)

## Relationships

### Inherits From
- [Iterable](../Swift/iterable.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxiterable)*