# init(_:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer  
**Required**: Yes

Creates a new value, rounded to the closest possible representation.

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
init<Source>(_ value: Source) where Source : BinaryInteger
```

## Discussion

If two representable values are equally close, the result is the value with more trailing zeros in its significand bit pattern.

## Parameters

- `value`: The integer to convert to a floating-point value.

## Default Implementations

### BinaryFloatingPoint Implementations
- [init<Source>(Source)](../binaryfloatingpoint/init%28_%29-17tah.md)
  Creates a new instance from the given value, rounded to the closest possible representation.
- [init<Source>(Source)](../binaryfloatingpoint/init%28_%29-5p0og.md)
  Creates a new value, rounded to the closest possible representation.

## See Also

### Creating a floating point value
- [init(Int)](./init%28_%29-2xwlo.md)
  Creates a new value, rounded to the closest possible representation.
- [init?<Source>(exactly: Source)](./init%28exactly%29.md)
  Creates a new value, if the given integer can be represented exactly.
- [init(sign: FloatingPointSign, exponent: Self.Exponent, significand: Self)](./init%28sign,exponent,significand%29.md)
  Creates a new value from the given sign, exponent, and significand.
- [init(signOf: Self, magnitudeOf: Self)](./init%28signof,magnitudeof%29.md)
  Creates a new floating-point value using the sign of one value and the magnitude of another.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/init(_:)-2f8bx)*