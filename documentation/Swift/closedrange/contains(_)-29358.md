# contains(_:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Returns a Boolean value indicating whether the given range is contained within this closed range.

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
func contains(_ other: Range<Bound>) -> Bool
```

Available when `Bound` conforms to `Strideable` and `Bound.Stride` conforms to `SignedInteger`.

## Return Value

`true` if `other` is empty or wholly contained within this closed range; otherwise, `false`.

## Discussion

The given range is contained within this closed range if the elements of the range are all contained within this closed range.

```swift
let range = 0...10
range.contains(5..<7)     // true
range.contains(5..<10)    // true
range.contains(5..<12)    // false

// Note that `5..<11` contains 5, 6, 7, 8, 9, and 10.
range.contains(5..<11)    // true
```

Additionally, passing any empty range as `other` results in the value `true`, even if the empty range’s bounds are outside the bounds of this closed range.

```swift
range.contains(3..<3)     // true
range.contains(20..<20)   // true
```

> **Complexity**: O(1)

## Parameters

- `other`: A range to check for containment within this closed range.

## See Also

### Checking for Containment
- [func contains(Bound) -> Bool](./contains%28_%29-9hh5n.md)
  Returns a Boolean value indicating whether the given element is contained within the range.
- [func contains(ClosedRange<Bound>) -> Bool](./contains%28_%29-822cl.md)
  Returns a Boolean value indicating whether the given closed range is contained within this closed range.
- [static func ~= (Self, Self.Bound) -> Bool](./tildeeq%28_,_%29.md)
  Returns a Boolean value indicating whether a value is included in a range.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/closedrange/contains(_:)-29358)*