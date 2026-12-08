# isTriviallyIdentical(to:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Returns a boolean value indicating whether this dictionary is identical to `other`.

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
func isTriviallyIdentical(to other: Dictionary<Key, Value>) -> Bool
```

Available when `Key` conforms to `Hashable`.

## Discussion

Two dictionary values are identical if there is no way to distinguish between them.

For any values `a`, `b`, and `c`:

- `a.isTriviallyIdentical(to: a)` is always `true`. (Reflexivity)
- `a.isTriviallyIdentical(to: b)` implies `b.isTriviallyIdentical(to: a)`. (Symmetry)
- If `a.isTriviallyIdentical(to: b)` and `b.isTriviallyIdentical(to: c)` are both `true`, then `a.isTriviallyIdentical(to: c)` is also `true`. (Transitivity)
- If `a` and `b` are `Equatable`, then `a.isTriviallyIdentical(b)` implies `a == b`. `a == b` does not imply `a.isTriviallyIdentical(b)`

Values produced by copying the same value, with no intervening mutations, will compare identical:

```swift
let d = c
print(c.isTriviallyIdentical(to: d))
// Prints true
```

Comparing dictionaries this way includes comparing (normally) hidden implementation details such as the memory location of any underlying dictionary storage object. Therefore, identical dictionaries are guaranteed to compare equal with `==`, but not all equal dictionaries are considered identical.

> **Complexity**: O(1)

## See Also

### Comparing Dictionaries
- [static func == ([Key : Value], [Key : Value]) -> Bool](./eqeq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are equal.
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29.md)
  Returns a Boolean value indicating whether two values are not equal.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/dictionary/istriviallyidentical(to:))*