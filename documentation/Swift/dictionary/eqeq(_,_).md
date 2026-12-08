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
static func == (lhs: [Key : Value], rhs: [Key : Value]) -> Bool
```

Available when `Key` conforms to `Hashable` and `Value` conforms to `Equatable`.

## Discussion

Equality is the inverse of inequality. For any values `a` and `b`, `a == b` implies that `a != b` is `false`.

## Parameters

- `lhs`: A value to compare.
- `rhs`: Another value to compare.

## See Also

### Comparing Dictionaries
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are not equal.
- [func isTriviallyIdentical(to: Dictionary<Key, Value>) -> Bool](./istriviallyidentical%28to%29.md)
  Returns a boolean value indicating whether this dictionary is identical to `other`.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/dictionary/==(_:_:))*