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
static func == (x: Self, y: Self) -> Bool
```

## Discussion

Equality is the inverse of inequality. For any values `a` and `b`, `a == b` implies that `a != b` is `false`.

## See Also

### Comparing Pointers
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29-9vqnj.md)
  Returns a Boolean value indicating whether two values are not equal.
- [static func != <Other>(Self, Other) -> Bool](./noteq%28_,_%29-48qvt.md)
  Returns a Boolean value indicating whether two pointers represent different memory addresses.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/autoreleasingunsafemutablepointer/==(_:_:)-4wfti)*