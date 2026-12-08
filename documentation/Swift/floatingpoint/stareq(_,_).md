# *=(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator  
**Required**: Yes

Multiplies two values and stores the result in the left-hand-side variable, rounding to a representable value.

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
override static func *= (lhs: inout Self, rhs: Self)
```

## Parameters

- `lhs`: The first value to multiply.
- `rhs`: The second value to multiply.

## See Also

### Performing arithmetic with assignment
- [static func += (inout Self, Self)](./pluseq%28_,_%29.md)
  Adds two values and stores the result in the left-hand-side variable, rounded to a representable value.
- [static func -= (inout Self, Self)](./minuseq%28_,_%29.md)
  Subtracts the second value from the first and stores the difference in the left-hand-side variable, rounding to a representable value.
- [static func /= (inout Self, Self)](./opeq%28_,_%29.md)
  Divides the first value by the second and stores the quotient in the left-hand-side variable, rounding to a representable value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/*=(_:_:))*