# Representing spans of time with date intervals

**Framework**: Foundation  
**Role**: Article

Create a span with a start and an end, check whether dates fall inside it, and compare it with other spans.

## Overview

A [`DateInterval`](./dateinterval.md) is a span of time with a position on the timeline. It holds a start date and a duration, so it describes when something begins and ends, not only how long it lasts.

Use a [`DateInterval`](./dateinterval.md) when you need to know when a span begins and ends, such as an outage, a meeting, or a booking window. This article covers creating a [`DateInterval`](./dateinterval.md), comparing it to dates and other spans, and ordering a collection of them.

For more information on using a [`Date`](./date.md), see [Comparing points in time and time spans](./comparing-points-in-time-and-time-spans.md).

### Represent a span with endpoints

Create a [`DateInterval`](./dateinterval.md) from a start and a duration or from a start and an end; for example:

```swift
let startDate = Date.now
let meeting = DateInterval(start: startDate, duration: 3600)
let shorter = DateInterval(start: startDate, end: startDate.addingTimeInterval(1800))
```

The [`end`](./dateinterval/end.md) date can’t be earlier than the [`start`](./dateinterval/start.md) date, and the [`duration`](./dateinterval/duration.md) can’t be negative.

Validate values that come from outside your app before you construct or modify an interval. A zero-length interval is valid, so the start and the end can be equal.

### Schedule using date intervals

Scheduling depends on whether a moment falls inside a span, and whether two spans overlap. You can check both using a [`DateInterval`](./dateinterval.md).

The [`contains(_:)`](./dateinterval/contains%28_%29.md) method checks whether a [`DateInterval`](./dateinterval.md) contains a single point in time. The [`intersects(_:)`](./dateinterval/intersects%28_%29.md) method returns a [`Bool`](../Swift/bool.md) for whether two spans overlap at all, and the [`intersection(with:)`](./dateinterval/intersection%28with%29.md) method returns the overlapping span itself, or `nil` when the two spans don’t overlap. Both methods count a shared endpoint as an intersection, so two spans that only touch intersect, and their intersection is a zero-length interval.

```swift
let outage = DateInterval(start: Date.now, duration: 3600)
let event = Date.now.addingTimeInterval(120)
let window = DateInterval(start: Date.now.addingTimeInterval(1800), duration: 3600)

if outage.contains(event) {
    // The event falls inside the outage.
}

if let clash = outage.intersection(with: window) {
    _ = clash.duration
}
```

### Compare two spans directly

Call [`compare(_:)`](./dateinterval/compare%28_%29.md) to find out how one span orders against another. Like comparing two dates, it returns a [`ComparisonResult`](./comparisonresult.md).

The comparison works in two stages. A span that starts earlier is [`ComparisonResult.orderedAscending`](./comparisonresult/orderedascending.md) regardless of how long either span lasts. When the start dates match, the longer span is [`ComparisonResult.orderedDescending`](./comparisonresult/ordereddescending.md), and two spans with the same start and duration are [`ComparisonResult.orderedSame`](./comparisonresult/orderedsame.md).

```swift
let start = Date(timeIntervalSinceReferenceDate: 0)
let long = DateInterval(start: start, duration: 3600)
let short = DateInterval(start: start, duration: 1800)
let later = DateInterval(start: start.addingTimeInterval(1800), duration: 3600)

// The result is .orderedAscending, because `long` starts earlier.
let byStart = long.compare(later)
// The result is .orderedDescending, because the start dates match and `long` lasts longer.
let byDuration = long.compare(short)
// The result is .orderedSame, because `long` is the same as itself.
let identical = long.compare(long)
```

### Order a collection of time spans

Because [`DateInterval`](./dateinterval.md) conforms to [`Comparable`](../Swift/comparable.md), you can sort a collection of spans directly. Sorting applies the same comparison to each pair, so spans sort by start date. If two spans have the same start date, the shorter one sorts first. For example:

```swift
let start = Date(timeIntervalSinceReferenceDate: 0)
let later = DateInterval(start: start.addingTimeInterval(3600), duration: 1800)
let long = DateInterval(start: start, duration: 3600)
let short = DateInterval(start: start, duration: 1800)

let ordered = [later, long, short].sorted()
// ordered == [short, long, later]
```

## See Also

### Essentials
- [Comparing points in time and time spans](./comparing-points-in-time-and-time-spans.md)
  Order events, measure the spans between them, and convert a date to a number using its position on a timeline.
- [Using calendars and date components](./using-calendars-and-date-components.md)
  Create dates from fields like year, month, and day, read those fields back, and account for time zones, calendars, and week numbering.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/representing-spans-of-time-with-date-intervals)*