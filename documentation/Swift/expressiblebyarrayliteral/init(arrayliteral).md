# init(arrayLiteral:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer  
**Required**: Yes

Creates an instance initialized with the given elements.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 13.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
init(arrayLiteral elements: Self.ArrayLiteralElement...)
```

## Default Implementations

### CxxSet Implementations
- [init(arrayLiteral: Self.Element...)](../../Cxx/cxxset/init%28arrayliteral%29.md)
### CxxVector Implementations
- [init(arrayLiteral: Self.Element...)](../../Cxx/cxxvector/init%28arrayliteral%29.md)
### ExpressibleByArrayLiteral Implementations
- [init(arrayLiteral: Self.Scalar...)](./init%28arrayliteral%29-9x660.md)
  Creates a vector from the specified elements.
- [init(arrayLiteral: Self.Element...)](./init%28arrayliteral%29-q0d7.md)
  Creates a set containing the elements of the given array literal.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/expressiblebyarrayliteral/init(arrayliteral:))*