# ==(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether two values are equal.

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
static func == (lhs: Character, rhs: Character) -> Bool
```

## Discussion

Equality is the inverse of inequality. For any values `a` and `b`, `a == b` implies that `a != b` is `false`.

## Parameters

- `lhs`: A value to compare.
- `rhs`: Another value to compare.

## See Also

### Comparing Characters
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are not equal.
- [static func < (Character, Character) -> Bool](./op%28_,_%29.md)
  Returns a Boolean value indicating whether the value of the first argument is less than that of the second argument.
- [static func <= (borrowing Self, borrowing Self) -> Bool](./opeq%28_,_%29-5i1qb.md)
  Returns a Boolean value indicating whether the value of the first argument is less than or equal to that of the second argument.
- [static func > (borrowing Self, borrowing Self) -> Bool](./op%28_,_%29-3izqe.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than that of the second argument.
- [static func >= (borrowing Self, borrowing Self) -> Bool](./opeq%28_,_%29-5nvyz.md)
  Returns a Boolean value indicating whether the value of the first argument is greater than or equal to that of the second argument.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/character/==(_:_:))*