# significand

**Framework**: Swift  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The significand of the floating-point value.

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
var significand: Self { get }
```

## Discussion

The magnitude of a floating-point value `x` of type `F` can be calculated by using the following formula, where `**` is exponentiation:

```swift
x.significand * (F.radix ** x.exponent)
```

In the next example, `y` has a value of `21.5`, which is encoded as `1.34375 * 2 ** 4`. The significand of `y` is therefore 1.34375.

```swift
let y: Double = 21.5
// y.significand == 1.34375
// y.exponent == 4
// Double.radix == 2
```

If a type’s radix is 2, then for finite nonzero numbers, the significand is in the range `1.0 ..< 2.0`. For other values of `x`, `x.significand` is defined as follows:

- If `x` is zero, then `x.significand` is 0.0.
- If `x` is infinite, then `x.significand` is infinity.
- If `x` is NaN, then `x.significand` is NaN.

> **Note**: The significand is frequently also called the *mantissa*, but significand is the preferred terminology in the [IEEE 754 specification](http://ieeexplore.ieee.org/servlet/opac?punumber=4610933), to allay confusion with the use of mantissa for the fractional part of a logarithm.

## See Also

### Querying a floating point value
- [var sign: FloatingPointSign](./sign.md)
  The sign of the floating-point value.
- [var exponent: Self.Exponent](./exponent-swift.property.md)
  The exponent of the floating-point value.
- [associatedtype Exponent : SignedInteger](./exponent-swift.associatedtype.md)
  A type that can represent any written exponent.
- [var floatingPointClass: FloatingPointClassification](./floatingpointclass.md)
  The classification of this value.
- [enum FloatingPointClassification](../floatingpointclassification.md)
  The IEEE 754 floating-point classes.
- [var ulp: Self](./ulp.md)
  The unit in the last place of this value.
- [var nextDown: Self](./nextdown.md)
  The greatest representable value that compares less than this value.
- [var nextUp: Self](./nextup.md)
  The least representable value that compares greater than this value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/significand)*