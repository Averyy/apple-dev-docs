# contains(_:)

**Framework**: Swift  
**Kind**: method  
**Role**: Instance Method

Returns a Boolean value indicating whether the given element is contained within the range.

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
func contains(_ element: Bound) -> Bool
```

Available when `Bound` conforms to `Comparable`.

## Return Value

`true` if `element` is contained in the range; otherwise, `false`.

## Discussion

A `ClosedRange` instance contains both its lower and upper bound. `element` is contained in the range if it is between the two bounds or equal to either bound.

## Parameters

- `element`: The element to check for containment.

## See Also

### Checking for Containment
- [func contains(ClosedRange<Bound>) -> Bool](./contains%28_%29-822cl.md)
  Returns a Boolean value indicating whether the given closed range is contained within this closed range.
- [func contains(Range<Bound>) -> Bool](./contains%28_%29-29358.md)
  Returns a Boolean value indicating whether the given range is contained within this closed range.
- [static func ~= (Self, Self.Bound) -> Bool](./tildeeq%28_,_%29.md)
  Returns a Boolean value indicating whether a value is included in a range.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/closedrange/contains(_:)-9hh5n)*