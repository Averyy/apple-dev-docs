# UnsafeCxxRandomAccessIterator

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

Bridged C++ iterator that allows computing the distance between two of its instances, and advancing an instance by a given number of elements.

## Declaration

```swift
protocol UnsafeCxxRandomAccessIterator : UnsafeCxxInputIterator
```

## Overview

Mostly useful for conforming a type to the `CxxRandomAccessCollection` protocol and should not generally be used directly.

> **See Also**: https://en.cppreference.com/w/cpp/named_req/RandomAccessIterator

## Topics

### Operators
- [static func += (inout Self, Self.Distance)](./unsafecxxrandomaccessiterator/pluseq%28_,_%29.md)
- [static func - (Self, Self) -> Self.Distance](./unsafecxxrandomaccessiterator/minus%28_,_%29.md)
### Associated Types
- [associatedtype Distance : BinaryInteger](./unsafecxxrandomaccessiterator/distance.md)

## Relationships

### Inherits From
- [Equatable](../Swift/equatable.md)
- [UnsafeCxxInputIterator](./unsafecxxinputiterator.md)
### Inherited By
- [UnsafeCxxContiguousIterator](./unsafecxxcontiguousiterator.md)
- [UnsafeCxxMutableContiguousIterator](./unsafecxxmutablecontiguousiterator.md)
- [UnsafeCxxMutableRandomAccessIterator](./unsafecxxmutablerandomaccessiterator.md)
### Conforming Types
- [UnsafeMutablePointer](../Swift/unsafemutablepointer.md)
- [UnsafePointer](../Swift/unsafepointer.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/unsafecxxrandomaccessiterator)*