# mapValues(_:)

**Framework**: Cxx  
**Kind**: method  
**Role**: Instance Method

## Declaration

```swift
func mapValues<R, E>(_ transform: (Self.Value) throws(E) -> R.Value) throws(E) -> R where R : CxxDictionary, E : Error, Self.Key == R.Key
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/mapvalues(_:)-46s22)*