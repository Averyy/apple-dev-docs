# UnsafeCxxInputIterator

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

Bridged C++ iterator that allows to traverse the elements of a sequence using a for-in loop.

## Declaration

```swift
protocol UnsafeCxxInputIterator : Equatable
```

## Overview

Mostly useful for conforming a type to the `CxxSequence` protocol. Do not directly use this protocol in Swift.

> **See Also**: https://en.cppreference.com/w/cpp/named_req/InputIterator

## Topics

### Associated Types
- [associatedtype DereferenceResult](./unsafecxxinputiterator/dereferenceresult.md)
- [associatedtype Pointee : ~Copyable](./unsafecxxinputiterator/pointee-swift.associatedtype.md)
### Instance Properties
- [var pointee: Self.Pointee](./unsafecxxinputiterator/pointee-swift.property.md)
  Returns the unwrapped result of C++ `operator*()`.
### Instance Methods
- [func successor() -> Self](./unsafecxxinputiterator/successor%28%29.md)
  Returns an iterator pointing to the next item in the sequence.

## Relationships

### Inherits From
- [Equatable](../Swift/equatable.md)
### Inherited By
- [UnsafeCxxContiguousIterator](./unsafecxxcontiguousiterator.md)
- [UnsafeCxxMutableContiguousIterator](./unsafecxxmutablecontiguousiterator.md)
- [UnsafeCxxMutableInputIterator](./unsafecxxmutableinputiterator.md)
- [UnsafeCxxMutableRandomAccessIterator](./unsafecxxmutablerandomaccessiterator.md)
- [UnsafeCxxRandomAccessIterator](./unsafecxxrandomaccessiterator.md)
### Conforming Types
- [Optional](../Swift/optional.md)
- [UnsafeMutablePointer](../Swift/unsafemutablepointer.md)
- [UnsafePointer](../Swift/unsafepointer.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/unsafecxxinputiterator)*