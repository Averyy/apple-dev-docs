# compare(_:)

**Framework**: Foundation  
**Kind**: method  
**Role**: Instance Method

Compares another date to this one.

**Availability**:
- iOS 8.0+
- iPadOS 8.0+
- Mac Catalyst 8.0+
- macOS 10.10+
- tvOS 9.0+
- visionOS 1.0+
- watchOS 2.0+

## Declaration

```swift
func compare(_ other: Date) -> ComparisonResult
```

## Mentions

- [Comparing points in time and time spans](../comparing-points-in-time-and-time-spans.md)

## Parameters

- `other`: Another date.

## See Also

### Comparing Dates
- [static func == (Date, Date) -> Bool](./eqeq%28_,_%29.md)
  Returns true if the two `Date` values represent the same point in time.
- [static func > (Date, Date) -> Bool](./op%28_,_%29-880ns.md)
  Returns true if the left hand `Date` is later in time than the right hand `Date`.
- [static func >= (Date, Date) -> Bool](./opeq%28_,_%29-9dues.md)
  Returns true if the left hand `Date` is later in time than or equal to the right hand `Date`.
- [static func < (Date, Date) -> Bool](./op%28_,_%29-42kro.md)
  Returns true if the left hand `Date` is earlier in time than the right hand `Date`.
- [static func <= (Date, Date) -> Bool](./opeq%28_,_%29-9co12.md)
  Returns true if the left hand `Date` is earlier in time than or equal to the right hand `Date`.
- [func distance(to: Date) -> TimeInterval](./distance%28to%29.md)
  Returns the distance from this date to another date, specified as a time interval.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/date/compare(_:))*