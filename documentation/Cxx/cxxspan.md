# CxxSpan

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

A C++ type that is an object that can refer to a contiguous sequence of objects.

## Declaration

```swift
protocol CxxSpan<Element>
```

## Overview

C++ standard library type `std::span` conforms to this protocol.

## Topics

### Associated Types
- [associatedtype Element : ~Copyable](./cxxspan/element.md)
- [associatedtype Size : BinaryInteger](./cxxspan/size.md)
### Initializers
- [init()](./cxxspan/init%28%29.md)
- [init(UnsafeMutableBufferPointer<Self.Element>)](./cxxspan/init%28_%29-1orx7.md)
- [init(UnsafeBufferPointer<Self.Element>)](./cxxspan/init%28_%29-73hp6.md)
  Creates a C++ span from a Swift UnsafeBufferPointer
- [init(Span<Self.Element>)](./cxxspan/init%28_%29-749nt.md)
- [init(UnsafePointer<Self.Element>!, Self.Size)](./cxxspan/init%28_,_%29.md)
### Instance Methods
- [func size() -> Self.Size](./cxxspan/size%28%29.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxspan)*