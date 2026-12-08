# !=(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether the right-hand-side argument is not `nil`.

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
static func != (lhs: _OptionalNilComparisonType, rhs: borrowing Wrapped?) -> Bool
```

## Discussion

You can use this not-equal-to operator (`!=`) to test whether an optional instance is not `nil` even when the wrapped value’s type does not conform to the `Equatable` protocol.

The following example declares the `stream` variable as an optional instance of a hypothetical `DataStream` type. Although `DataStream` is not an `Equatable` type, this operator allows checking whether `stream` wraps a value and is therefore not `nil`.

```swift
var stream: DataStream? = fetchDataStream()
if nil != stream {
    print("The data stream has been configured.")
}
// Prints "The data stream has been configured."
```

## Parameters

- `lhs`: A `nil` literal.
- `rhs`: A value to compare to `nil`.

## See Also

### Comparing Optional Values
- [static func == (Wrapped?, Wrapped?) -> Bool](./eqeq%28_,_%29-m6x.md)
  Returns a Boolean value indicating whether two optional instances are equal.
- [static func == (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./eqeq%28_,_%29-1j2c8.md)
  Returns a Boolean value indicating whether the right-hand-side argument is `nil`.
- [static func == (borrowing Wrapped?, _OptionalNilComparisonType) -> Bool](./eqeq%28_,_%29-2tyup.md)
  Returns a Boolean value indicating whether the left-hand-side argument is `nil`.
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29-9vqn3.md)
  Returns a Boolean value indicating whether two values are not equal.
- [static func != (borrowing Wrapped?, _OptionalNilComparisonType) -> Bool](./noteq%28_,_%29-9e46a.md)
  Returns a Boolean value indicating whether the left-hand-side argument is not `nil`.
- [static func ~= (_OptionalNilComparisonType, borrowing Wrapped?) -> Bool](./tildeeq%28_,_%29.md)
  Returns a Boolean value indicating whether an argument matches `nil`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/optional/!=(_:_:)-6y4t6)*