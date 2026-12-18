# merging(_:uniquingKeysWith:)

**Framework**: Cxx  
**Kind**: method  
**Role**: Instance Method

## Declaration

```swift
func merging<E>(_ other: Dictionary<Self.Key, Self.Value>, uniquingKeysWith combine: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E) -> Self where E : Error, Self.Key : Hashable
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/merging(_:uniquingkeyswith:)-6epld)*