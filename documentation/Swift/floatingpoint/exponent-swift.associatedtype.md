# Exponent

**Framework**: Swift  
**Kind**: associatedtype  
**Role**: Associated Type  
**Required**: Yes

A type that can represent any written exponent.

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
associatedtype Exponent : SignedInteger
```

## See Also

### Querying a floating point value
- [var sign: FloatingPointSign](./sign.md)
  The sign of the floating-point value.
- [var significand: Self](./significand.md)
  The significand of the floating-point value.
- [var exponent: Self.Exponent](./exponent-swift.property.md)
  The exponent of the floating-point value.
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

*[View on Apple Developer](https://developer.apple.com/documentation/swift/floatingpoint/exponent-swift.associatedtype)*