# UnsafeCxxContiguousIterator

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

Bridged C++ iterator that allows traversing elements of a random access collection that are stored in contiguous memory segments.

## Declaration

```swift
protocol UnsafeCxxContiguousIterator : UnsafeCxxRandomAccessIterator
```

## Overview

Mostly useful for optimizing operations with containers that conform to `CxxRandomAccessCollection` and should not generally be used directly.

> **See Also**: https://en.cppreference.com/w/cpp/named_req/ContiguousIterator

## Relationships

### Inherits From
- [Equatable](../Swift/equatable.md)
- [UnsafeCxxInputIterator](./unsafecxxinputiterator.md)
- [UnsafeCxxRandomAccessIterator](./unsafecxxrandomaccessiterator.md)
### Inherited By
- [UnsafeCxxMutableContiguousIterator](./unsafecxxmutablecontiguousiterator.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/unsafecxxcontiguousiterator)*