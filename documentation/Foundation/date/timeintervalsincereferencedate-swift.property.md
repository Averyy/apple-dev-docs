# timeIntervalSinceReferenceDate

**Framework**: Foundation  
**Kind**: property  
**Role**: Instance Property

The interval between the date value and 00:00:00 UTC on 1 January 2001.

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
var timeIntervalSinceReferenceDate: TimeInterval { get }
```

## Mentions

- [Comparing points in time and time spans](../comparing-points-in-time-and-time-spans.md)

## Discussion

This property’s value is negative if the date object is earlier than the system’s absolute reference date (00:00:00 UTC on 1 January 2001).

## See Also

### Getting Time Intervals
- [func timeIntervalSince(Date) -> TimeInterval](./timeintervalsince%28_%29.md)
  Returns the interval between this date and another given date.
- [var timeIntervalSinceNow: TimeInterval](./timeintervalsincenow.md)
  The time interval between the date value and the current date and time.
- [var timeIntervalSince1970: TimeInterval](./timeintervalsince1970.md)
  The interval between the date value and 00:00:00 UTC on 1 January 1970.
- [static var timeIntervalSinceReferenceDate: TimeInterval](./timeintervalsincereferencedate-swift.type.property.md)
  The interval between 00:00:00 UTC on 1 January 2001 and the current date and time.
- [static let timeIntervalBetween1970AndReferenceDate: Double](./timeintervalbetween1970andreferencedate.md)
  The number of seconds from 1 January 1970 to the reference date, 1 January 2001.
- [typealias Stride](./stride.md)
  A type alias to define the stride of a date.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/date/timeintervalsincereferencedate-swift.property)*