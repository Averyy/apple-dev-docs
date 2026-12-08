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

## Return Value

`true` if `element` is contained in the range; otherwise, `false`.

## Discussion

Because `Range` represents a half-open range, a `Range` instance does not contain its upper bound. `element` is contained in the range if it is greater than or equal to the lower bound and less than the upper bound.

## Parameters

- `element`: The element to check for containment.

## See Also

### Checking for Containment
- [func contains(ClosedRange<Bound>) -> Bool](./contains%28_%29-680jp.md)
  Returns a Boolean value indicating whether the given closed range is contained within this range.
- [func contains(Range<Bound>) -> Bool](./contains%28_%29-4xxju.md)
  Returns a Boolean value indicating whether the given range is contained within this range.
- [static func ~= (Self, Self.Bound) -> Bool](./tildeeq%28_,_%29.md)
  Returns a Boolean value indicating whether a value is included in a range.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/range/contains(_:)-76nb4)*