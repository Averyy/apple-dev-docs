# CxxRandomAccessCollection

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

## Declaration

```swift
protocol CxxRandomAccessCollection<Element> : CxxSequence, RandomAccessCollection where Self.RawIterator : UnsafeCxxRandomAccessIterator
```

## Topics

### Associated Types
- [associatedtype Element](./cxxrandomaccesscollection/element.md)
  A type representing the sequence’s elements.
- [associatedtype Index = Int](./cxxrandomaccesscollection/index.md)
  A type that represents a position in the collection.
- [associatedtype Indices = Range<Int>](./cxxrandomaccesscollection/indices.md)
  A type that represents the indices that are valid for subscripting the collection, in ascending order.
- [associatedtype Iterator = CxxIterator<Self>](./cxxrandomaccesscollection/iterator.md)
- [associatedtype RawIterator](./cxxrandomaccesscollection/rawiterator.md)
- [associatedtype SubSequence = Slice<Self>](./cxxrandomaccesscollection/subsequence.md)
  A collection representing a contiguous subrange of this collection’s elements. The subsequence shares indices with the original collection.

## Relationships

### Inherits From
- [BidirectionalCollection](../Swift/bidirectionalcollection.md)
- [Collection](../Swift/collection.md)
- [CxxConvertibleToCollection](./cxxconvertibletocollection.md)
- [CxxSequence](./cxxsequence.md)
- [RandomAccessCollection](../Swift/randomaccesscollection.md)
- [Sequence](../Swift/sequence.md)
### Inherited By
- [CxxMutableRandomAccessCollection](./cxxmutablerandomaccesscollection.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxrandomaccesscollection)*