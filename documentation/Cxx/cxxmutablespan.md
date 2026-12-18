# CxxMutableSpan

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

## Declaration

```swift
protocol CxxMutableSpan<Element>
```

## Topics

### Associated Types
- [associatedtype Element : ~Copyable](./cxxmutablespan/element.md)
- [associatedtype Size : BinaryInteger](./cxxmutablespan/size.md)
### Initializers
- [init()](./cxxmutablespan/init%28%29.md)
- [init(UnsafeMutableBufferPointer<Self.Element>)](./cxxmutablespan/init%28_%29-2yxw9.md)
  Creates a C++ span from a Swift UnsafeMutableBufferPointer
- [init(consuming MutableSpan<Self.Element>)](./cxxmutablespan/init%28_%29-6j9kz.md)
- [init(UnsafeMutablePointer<Self.Element>!, Self.Size)](./cxxmutablespan/init%28_,_%29.md)
### Instance Methods
- [func size() -> Self.Size](./cxxmutablespan/size%28%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxmutablespan)*