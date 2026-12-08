# init(exactly:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer  
**Required**: Yes

Creates a new value, if the given integer can be represented exactly.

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
init?<Source>(exactly value: Source) where Source : BinaryInteger
```

## Discussion

If the given integer cannot be represented exactly, the result is `nil`.

## Parameters

- `value`: The integer to convert to a floating-point value.

## Default Implementations

### BinaryFloatingPoint Implementations
- [init?<Source>(exactly: Source)](../binaryfloatingpoint/init%28exactly%29-6fobm.md)
  Creates a new instance from the given value, if it can be represented exactly.
- [init?<Source>(exactly: Source)](../binaryfloatingpoint/init%28exactly%29-9lyid.md)
  Creates a new value, if the given integer can be represented exactly.

## See Also

### Creating a floating point value
- [init<Source>(Source)](./init%28_%29-2f8bx.md)
  Creates a new value, rounded to the closest possible representation.
- [init(Int)](./init%28_%29-2xwlo.md)
  Creates a new value, rounded to the closest possible representation.
- [init(sign: FloatingPointSign, exponent: Self.Exponent, significand: Self)](./init%28sign,exponent,significand%29.md)
  Creates a new value from the given sign, exponent, and significand.
- [init(signOf: Self, magnitudeOf: Self)](./init%28signof,magnitudeof%29.md)
  Creates a new floating-point value using the sign of one value and the magnitude of another.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/init(exactly:))*