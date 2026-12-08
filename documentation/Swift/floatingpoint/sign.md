# sign

**Framework**: Swift  
**Kind**: property  
**Role**: Instance Property  
**Required**: Yes

The sign of the floating-point value.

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
var sign: FloatingPointSign { get }
```

## Discussion

The `sign` property is `.minus` if the value’s signbit is set, and `.plus` otherwise. For example:

```swift
let x = -33.375
// x.sign == .minus
```

Don’t use this property to check whether a floating point value is negative. For a value `x`, the comparison `x.sign == .minus` is not necessarily the same as `x < 0`. In particular, `x.sign == .minus` if `x` is -0, and while `x < 0` is always `false` if `x` is NaN, `x.sign` could be either `.plus` or `.minus`.

## See Also

### Querying a floating point value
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
- [var ulp: Self](./ulp.md)
  The unit in the last place of this value.
- [var nextDown: Self](./nextdown.md)
  The greatest representable value that compares less than this value.
- [var nextUp: Self](./nextup.md)
  The least representable value that compares greater than this value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/sign)*