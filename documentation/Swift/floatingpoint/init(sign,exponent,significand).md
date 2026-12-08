# init(sign:exponent:significand:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer  
**Required**: Yes

Creates a new value from the given sign, exponent, and significand.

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
init(sign: FloatingPointSign, exponent: Self.Exponent, significand: Self)
```

## Discussion

The following example uses this initializer to create a new `Double` instance. `Double` is a binary floating-point type that has a radix of `2`.

```swift
let x = Double(sign: .plus, exponent: -2, significand: 1.5)
// x == 0.375
```

This initializer is equivalent to the following calculation, where `**` is exponentiation, computed as if by a single, correctly rounded, floating-point operation:

```swift
let sign: FloatingPointSign = .plus
let exponent = -2
let significand = 1.5
let y = (sign == .minus ? -1 : 1) * significand * Double.radix ** exponent
// y == 0.375
```

As with any basic operation, if this value is outside the representable range of the type, overflow or underflow occurs, and zero, a subnormal value, or infinity may result. In addition, there are two other edge cases:

- If the value you pass to `significand` is zero or infinite, the result is zero or infinite, regardless of the value of `exponent`.
- If the value you pass to `significand` is NaN, the result is NaN.

For any floating-point value `x` of type `F`, the result of the following is equal to `x`, with the distinction that the result is canonicalized if `x` is in a noncanonical encoding:

```swift
let x0 = F(sign: x.sign, exponent: x.exponent, significand: x.significand)
```

This initializer implements the `scaleB` operation defined by the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933).

## Parameters

- `sign`: The sign to use for the new value.
- `exponent`: The new value’s exponent.
- `significand`: The new value’s significand.

## See Also

### Creating a floating point value
- [init<Source>(Source)](./init%28_%29-2f8bx.md)
  Creates a new value, rounded to the closest possible representation.
- [init(Int)](./init%28_%29-2xwlo.md)
  Creates a new value, rounded to the closest possible representation.
- [init?<Source>(exactly: Source)](./init%28exactly%29.md)
  Creates a new value, if the given integer can be represented exactly.
- [init(signOf: Self, magnitudeOf: Self)](./init%28signof,magnitudeof%29.md)
  Creates a new floating-point value using the sign of one value and the magnitude of another.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/init(sign:exponent:significand:))*