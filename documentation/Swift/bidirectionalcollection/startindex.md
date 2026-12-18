# startIndex

**Framework**: Swift  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The position of the first element in a nonempty collection.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
override var startIndex: Self.Index { get }
```

## Discussion

If the collection is empty, `startIndex` is equal to `endIndex`.

## Default Implementations

### CxxRandomAccessCollection Implementations
- [var startIndex: Int](../../Cxx/cxxrandomaccesscollection/startindex.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/bidirectionalcollection/startindex)*