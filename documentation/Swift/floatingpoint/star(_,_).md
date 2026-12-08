# *(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator  
**Required**: Yes

Multiplies two values and produces their product, rounding to a representable value.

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
override static func * (lhs: Self, rhs: Self) -> Self
```

## Discussion

The multiplication operator (`*`) calculates the product of its two arguments. For example:

```swift
let x = 7.5
let y = x * 2.25
// y == 16.875
```

The `*` operator implements the multiplication operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).

## Parameters

- `lhs`: The first value to multiply.
- `rhs`: The second value to multiply.

## See Also

### Performing arithmetic
- [static func + (Self, Self) -> Self](./plus%28_,_%29.md)
  Adds two values and produces their sum, rounded to a representable value.
- [static func - (Self, Self) -> Self](./minus%28_,_%29.md)
  Subtracts one value from another and produces their difference, rounded to a representable value.
- [static func - (Self) -> Self](./minus%28_%29.md)
  Calculates the additive inverse of a value.
- [static func / (Self, Self) -> Self](./op%28_,_%29.md)
  Returns the quotient of dividing the first value by the second, rounded to a representable value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/*(_:_:))*