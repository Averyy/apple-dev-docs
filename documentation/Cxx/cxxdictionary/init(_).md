# init(_:)

**Framework**: Cxx  
**Kind**: init  
**Role**: Initializer

Creates a C++ map containing the elements of a Swift Dictionary.

## Declaration

```swift
init(_ dictionary: Dictionary<Self.Key, Self.Value>) where Self.Key : Hashable
```

## Discussion

This initializes the map by copying every key and value of the dictionary.

> **Complexity**: O(*n*), where *n* is the number of entries in the Swift dictionary


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxdictionary/init(_:))*