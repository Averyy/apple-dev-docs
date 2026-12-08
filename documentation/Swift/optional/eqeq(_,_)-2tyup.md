# ==(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether the left-hand-side argument is `nil`.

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
static func == (lhs: borrowing Wrapped?, rhs: _OptionalNilComparisonType) -> Bool
```

## Discussion

You can use this equal-to operator (`==`) to test whether an optional instance is `nil` even when the wrapped value’s type does not conform to the `Equatable` protocol.

The following example declares the `stream` variable as an optional instance of a hypothetical `DataStream` type. Although `DataStream` is not an `Equatable` type, this operator allows checking whether `stream` is `nil`.

```swift
var stream: DataStream? = nil
if stream == nil {
    print("No data stream is configured.")
}
// Prints "No data stream is configured."
```

## Parameters

- `lhs`: A value to compare to `nil`.
- `rhs`: A `nil` literal.

## See Also

### Comparing Optional Values
- [static func == (Wrapped?, Wrapped?) -> Bool](./eqeq%28_,_%29-m6x.md)
  Returns a Boolean value indicating whether two optional instances are equal.
- [static func == (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./eqeq%28_,_%29-1j2c8.md)
  Returns a Boolean value indicating whether the right-hand-side argument is `nil`.
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29-9vqn3.md)
  Returns a Boolean value indicating whether two values are not equal.
- [static func != (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./noteq%28_,_%29-6y4t6.md)
  Returns a Boolean value indicating whether the right-hand-side argument is not `nil`.
- [static func != (borrowing Wrapped?, _OptionalNilComparisonType) -> Bool](./noteq%28_,_%29-9e46a.md)
  Returns a Boolean value indicating whether the left-hand-side argument is not `nil`.
- [static func ~= (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./tildeeq%28_,_%29.md)
  Returns a Boolean value indicating whether an argument matches `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/optional/==(_:_:)-2tyup)*