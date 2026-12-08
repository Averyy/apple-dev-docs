# !=(_:_:)

**Framework**: Swift  
**Kind**: op  
**Role**: Operator

Returns a Boolean value indicating whether two pointers represent different memory addresses.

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
static func != <Other>(lhs: Self, rhs: Other) -> Bool where Other : _Pointer
```

## Return Value

`true` if `lhs` and `rhs` reference different memory addresses; otherwise, `false`.

## Parameters

- `lhs`: A pointer.
- `rhs`: Another pointer.

## See Also

### Comparing Pointers
- [static func == (Self, Self) -> Bool](./eqeq%28_,_%29-4wfti.md)
  Returns a Boolean value indicating whether two values are equal.
- [static func != (borrowing Self, borrowing Self) -> Bool](./noteq%28_,_%29-9vqnj.md)
  Returns a Boolean value indicating whether two values are not equal.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/autoreleasingunsafemutablepointer/!=(_:_:)-48qvt)*