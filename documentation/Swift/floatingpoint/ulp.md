# ulp

**Framework**: Swift  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The unit in the last place of this value.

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
var ulp: Self { get }
```

## Discussion

This is the unit of the least significant digit in this value’s significand. For most numbers `x`, this is the difference between `x` and the next greater (in magnitude) representable number. There are some edge cases to be aware of:

- If `x` is not a finite number, then `x.ulp` is NaN.
- If `x` is very small in magnitude, then `x.ulp` may be a subnormal number. If a type does not support subnormals, `x.ulp` may be rounded to zero.
- `greatestFiniteMagnitude.ulp` is a finite number, even though the next greater representable value is `infinity`.

See also the `ulpOfOne` static property.

## See Also

### Querying a floating point value
- [var sign: FloatingPointSign](./sign.md)
  The sign of the floating-point value.
- [var significand: Self](./significand.md)
  The significand of the floating-point value.
- [var exponent: Self.Exponent](./exponent-swift.property.md)
  The exponent of the floating-point value.
- [associatedtype Exponent : SignedInteger](./exponent-swift.associatedtype.md)
  A type that can represent any written exponent.
- [var floatingPointClass: FloatingPointClassification](./floatingpointclass.md)
  The classification of this value.
- [enum FloatingPointClassification](../floatingpointclassification.md)
  The IEEE 754 floating-point classes.
- [var nextDown: Self](./nextdown.md)
  The greatest representable value that compares less than this value.
- [var nextUp: Self](./nextup.md)
  The least representable value that compares greater than this value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/ulp)*