# Element

**Framework**: Cxx  
**Kind**: associatedtype  
**Role**: Associated Type  
**Required**: Yes

## Declaration

```swift
associatedtype Element : CxxPair where Self.Element == Self.RawIterator.Pointee, Self.Key == Self.Element.First, Self.Value == Self.Element.Second
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/element)*