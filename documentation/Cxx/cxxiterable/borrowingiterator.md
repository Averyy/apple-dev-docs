# BorrowingIterator

**Framework**: Cxx  
**Kind**: associatedtype  
**Role**: Associated Type  
**Required**: Yes

A type that provides the sequence’s iteration interface and encapsulates its iteration state.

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
associatedtype BorrowingIterator : ~Copyable, ~Escapable = CxxBorrowingIterator<Self>
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxiterable/borrowingiterator)*