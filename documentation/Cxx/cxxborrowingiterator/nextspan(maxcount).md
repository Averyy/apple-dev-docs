# nextSpan(maxCount:)

**Framework**: Cxx  
**Kind**: method  
**Role**: Instance Method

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
mutating func nextSpan(maxCount: Int) -> Span<CxxBorrowingIterator<T>.Element>
```

Available when `T` conforms to `CxxIterable` and `T.RawIterator` conforms to `UnsafeCxxContiguousIterator`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxborrowingiterator/nextspan(maxcount:))*