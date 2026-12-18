# merge(_:uniquingKeysWith:)

**Framework**: Cxx  
**Kind**: method  
**Role**: Instance Method

## Declaration

```swift
mutating func merge<E>(_ other: Dictionary<Self.Key, Self.Value>, uniquingKeysWith combine: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E) where E : Error, Self.Key : Hashable
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/merge(_:uniquingkeyswith:)-5agb4)*