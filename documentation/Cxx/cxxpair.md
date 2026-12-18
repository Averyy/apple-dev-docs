# CxxPair

**Framework**: Cxx  
**Kind**: protocol  
**Role**: Protocol

A C++ type that represents a pair of two values.

## Declaration

```swift
protocol CxxPair<First, Second> : ~Copyable
```

## Overview

C++ standard library type `std::pair` conforms to this protocol.

## Topics

### Associated Types
- [associatedtype First : ~Copyable](./cxxpair/first-swift.associatedtype.md)
- [associatedtype Second : ~Copyable](./cxxpair/second-swift.associatedtype.md)
### Initializers
- [init(first: consuming Self.First, second: consuming Self.Second)](./cxxpair/init%28first,second%29.md)
### Instance Properties
- [var first: Self.First](./cxxpair/first-swift.property.md)
- [var second: Self.Second](./cxxpair/second-swift.property.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/cxx/cxxpair)*