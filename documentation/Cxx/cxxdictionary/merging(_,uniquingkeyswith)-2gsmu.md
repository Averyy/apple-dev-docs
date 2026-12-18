# merging(_:uniquingKeysWith:)

**Framework**: Cxx  
**Kind**: method  
**Role**: Instance Method

## Declaration

```swift
func merging<T, E>(_ other: T, uniquingKeysWith combine: (Self.Value, Self.Value) throws(E) -> Self.Value) throws(E) -> Self where T : CxxDictionary, E : Error, Self.Key == T.Key, Self.Value == T.Value
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/merging(_:uniquingkeyswith:)-2gsmu)*