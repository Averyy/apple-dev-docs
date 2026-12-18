# merging(_:uniquingKeysWith:)

**Framework**: Cxx  
**Kind**: method  
**Role**: Instance Method

## Declaration

```swift
func merging<S, E>(_ other: S, uniquingKeysWith combine: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E) -> Self where S : Sequence, E : Error, S.Element == (Self.Key, Self.Value)
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/merging(_:uniquingkeyswith:)-5ehky)*