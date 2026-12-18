# CxxBorrowingIterator

**Framework**: Cxx  
**Kind**: struct  
**Role**: Structure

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
@frozen
struct CxxBorrowingIterator<T> where T : CxxIterable, T : ~Copyable, T : ~Escapable, T.Element : ~Copyable
```

## Topics

### Initializers
- [init(begin: T.RawIterator, end: T.RawIterator, sequence: borrowing T)](./cxxborrowingiterator/init%28begin,end,sequence%29.md)
### Instance Properties
- [var count: Int](./cxxborrowingiterator/count.md)
### Instance Methods
- [func nextSpan() -> Span<CxxBorrowingIterator<T>.Element>](./cxxborrowingiterator/nextspan%28%29.md)
- [func nextSpan(maxCount: Int) -> Span<CxxBorrowingIterator<T>.Element>](./cxxborrowingiterator/nextspan%28maxcount%29.md)

## Relationships

### Conforms To
- [BorrowingIteratorProtocol](../Swift/borrowingiteratorprotocol.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxborrowingiterator)*