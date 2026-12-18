# init(grouping:by:)

**Framework**: Cxx  
**Kind**: init  
**Role**: Initializer

## Declaration

```swift
init<S>(grouping values: S, by keyForValue: (S.Element) throws -> Self.Key) rethrows where S : Sequence, Self.Value : CxxVector, S.Element == Self.Value.Element
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/init(grouping:by:))*