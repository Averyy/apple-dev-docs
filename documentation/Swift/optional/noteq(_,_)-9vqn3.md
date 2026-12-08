# !=(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether two values are not equal.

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
static func != (lhs: borrowing Self, rhs: borrowing Self) -> Bool
```

## Discussion

Inequality is the inverse of equality. For any values `a` and `b`, `a != b` implies that `a == b` is `false`.

This is the default implementation of the not-equal-to operator (`!=`) for any type that conforms to `Equatable`.

## Parameters

- `lhs`: A value to compare.
- `rhs`: Another value to compare.

## See Also

### Comparing Optional Values
- [static func == (Wrapped?, Wrapped?) -> Bool](./eqeq%28_,_%29-m6x.md)
  Returns a Boolean value indicating whether two optional instances are equal.
- [static func == (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./eqeq%28_,_%29-1j2c8.md)
  Returns a Boolean value indicating whether the right-hand-side argument is `nil`.
- [static func == (borrowing Wrapped?, _OptionalNilComparisonType) -> Bool](./eqeq%28_,_%29-2tyup.md)
  Returns a Boolean value indicating whether the left-hand-side argument is `nil`.
- [static func != (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./noteq%28_,_%29-6y4t6.md)
  Returns a Boolean value indicating whether the right-hand-side argument is not `nil`.
- [static func != (borrowing Wrapped?, _OptionalNilComparisonType) -> Bool](./noteq%28_,_%29-9e46a.md)
  Returns a Boolean value indicating whether the left-hand-side argument is not `nil`.
- [static func ~= (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./tildeeq%28_,_%29.md)
  Returns a Boolean value indicating whether an argument matches `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/optional/!=(_:_:)-9vqn3)*