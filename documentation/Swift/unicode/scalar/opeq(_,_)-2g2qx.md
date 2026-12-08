# >=(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.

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
static func >= (lhs: borrowing Self, rhs: borrowing Self) -> Bool
```

## Return Value

`true` if `lhs` is greater than or equal to `rhs`; otherwise, `false`.

## Discussion

This is the default implementation of the greater-than-or-equal-to operator (`>=`) for any type that conforms to `Comparable`.

## Parameters

- `lhs`: A value to compare.
- `rhs`: Another value to compare.

## See Also

### Comparing Scalars
- [static func == (Unicode.Scalar, Unicode.Scalar) -> Bool](./eqeq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are equal.
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are not equal.
- [static func < (Unicode.Scalar, Unicode.Scalar) -> Bool](./op%28_,_%29.md)
  Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.
- [static func <= (borrowing Self, borrowing Self) -> Bool](./opeq%28_,_%29-7hkwk.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func > (borrowing Self, borrowing Self) -> Bool](./op%28_,_%29-4qx8y.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/unicode/scalar/_=(_:_:)-2g2qx)*