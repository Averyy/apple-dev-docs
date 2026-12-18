# subscript(_:)

**Framework**: Cxx  
**Kind**: subscript  
**Role**: Instance Subscript

A C++ implementation of the subscript might be more performant. This overload should only be used if the C++ type does not define `operator[]`.

## Declaration

```swift
subscript(index: Int) -> Self.Element { get set }
```


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxmutablerandomaccesscollection/subscript(_:))*