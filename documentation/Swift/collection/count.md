# count

**Framework**: Swift  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The number of elements in the collection.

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
var count: Int { get }
```

## Discussion

To check whether a collection is empty, use its `isEmpty` property instead of comparing `count` to zero. Unless the collection guarantees random-access performance, calculating `count` can be an O(*n*) operation.

> **Complexity**: O(1) if the collection conforms to `RandomAccessCollection`; otherwise, O(*n*), where *n* is the length of the collection.

## Default Implementations

### Collection Implementations
- [var count: Int](./count-34z72.md)
  The number of elements in the collection.
### CxxRandomAccessCollection Implementations
- [var count: Int](../../Cxx/cxxrandomaccesscollection/count.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/collection/count)*