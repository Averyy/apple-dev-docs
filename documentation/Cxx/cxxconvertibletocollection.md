# CxxConvertibleToCollection

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

A C++ type that can be converted to a Swift collection.

## Declaration

```swift
protocol CxxConvertibleToCollection<Element>
```

## Topics

### Associated Types
- [associatedtype Element](./cxxconvertibletocollection/element.md)
- [associatedtype RawIterator : UnsafeCxxInputIterator](./cxxconvertibletocollection/rawiterator.md)
### Instance Methods
- [func forEach((Self.Element) throws -> Void) rethrows](./cxxconvertibletocollection/foreach%28_%29-5ds8r.md)
- [func forEach((Self.RawIterator.Pointee) throws -> Void) rethrows](./cxxconvertibletocollection/foreach%28_%29-7bkbm.md)

## Relationships

### Inherited By
- [CxxMutableRandomAccessCollection](./cxxmutablerandomaccesscollection.md)
- [CxxRandomAccessCollection](./cxxrandomaccesscollection.md)
- [CxxSequence](./cxxsequence.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxconvertibletocollection)*