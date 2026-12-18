# Comparing points in time and time spans

**Framework**: Foundation  
**Role**: Article

Order events, measure the spans between them, and convert a date to a number using its position on a timeline.

## Overview

A [`Date`](./date.md) is a single point on a timeline. It’s a number of seconds measured from a fixed reference point, 00:00:00 UTC on January 1, 2001. You can compare two dates without a calendar.

A single [`Date`](./date.md) value reads differently in every time zone. Nothing about the value changes between those readings; only the interpretation does. The moment 15:00 UTC on January 12, 2027 is 10:00 a.m. in New York and 4:00 a.m. on January 13 in Auckland.

Subtracting one [`Date`](./date.md) from another results in a duration, while adding a duration to a [`Date`](./date.md) results in another [`Date`](./date.md). [`timeIntervalSince(_:)`](./date/timeintervalsince%28_%29.md) subtracts the date you pass in from the date you call it on, while [`addingTimeInterval(_:)`](./date/addingtimeinterval%28_%29.md) adds a duration to a date.

A [`TimeInterval`](./timeinterval.md) is a count of whole or fractional seconds (duration), while a [`DateInterval`](./dateinterval.md) is a time span with a start date and an end date.

### Get the current moment

The [`Date`](./date.md) property [`now`](./date/now.md) gives you the point in time at which you read it. The [`init()`](./date/init%28%29.md) initializer does the same thing. The following example captures the current moment:

```swift
let start = Date.now
let same = Date()
```

When you need the current time again, ask for it again:

```swift
let created = Date.now
// The user edits the entry.
let modified = Date.now
```

If the system clock changes between two readings of [`now`](./date/now.md), the span between them is off. To measure how long work takes, use [`ContinuousClock`](../Swift/continuousclock.md), which always increments:

```swift
let clock = ContinuousClock()
let duration = clock.measure {
    // Do some work.
}
```

### Compare and order two dates

Because [`Date`](./date.md) conforms to [`Comparable`](../Swift/comparable.md), you can use comparison operators like `<`, `==`, and `>=`. An earlier point in time is less than a later one. For example:

```swift
let deadline = Date.now.addingTimeInterval(-3600)
  // Adding a negative interval to now results in a date in the past.

if deadline < .now {
    // The deadline is in the past.
}
```

To find out whether a date is before, after, or the same as another date, use the [`compare(_:)`](./date/compare%28_%29.md) method, which returns a [`ComparisonResult`](./comparisonresult.md).

### Sort a collection of dates

Sorting uses the same ordering as comparison, so you can sort any collection of values that carry a date. The following example sorts a list of entries by creation date:

```swift
struct Entry {
    let title: String
    let created: Date
}

let entries = [
    Entry(title: "Third", created: Date(timeIntervalSinceReferenceDate: 7200)),
    Entry(title: "First", created: Date(timeIntervalSinceReferenceDate: 0)),
    Entry(title: "Second", created: Date(timeIntervalSinceReferenceDate: 3600))
]

let ordered = entries.sorted { $0.created < $1.created }
// ordered.map({$0.title}) == ["First", "Second", "Third"]
```

### Represent the distant past and distant future

Some values have no meaningful date, but they’re a useful tool for representing certain ideas, such as an expiry that never arrives. Foundation provides two [`Date`](./date.md) objects without meaningful dates.

Use [`distantPast`](./date/distantpast.md) and [`distantFuture`](./date/distantfuture.md) where you need a date that always sorts first or last. Both are real dates rather than infinities. They’re centuries away from the present, so they’re far enough out to sort and compare against safely, but you can do arithmetic on them. The following example marks an expiry that never arrives and a last-seen time for something that has never been seen:

```swift
var expiry = Date.distantFuture
var lastSeen = Date.distantPast
```

### Measure the time between two dates

To get the time between two dates as a number of seconds or as a span, use one of the following:

- **[`timeIntervalSince(_:)`](./date/timeintervalsince%28_%29.md)**: A method on [`Date`](./date.md) that returns the number of seconds between two dates as a [`TimeInterval`](./timeinterval.md)
- **[`init(start:end:)`](./dateinterval/init%28start,end%29.md)**: An initializer that creates a [`DateInterval`](./dateinterval.md) from a start date and an end date
- **[`init(start:duration:)`](./dateinterval/init%28start,duration%29.md)**: An initializer that creates a [`DateInterval`](./dateinterval.md) from a start date and a duration

A [`TimeInterval`](./timeinterval.md) is a type alias for [`Double`](../Swift/double.md) that always counts seconds, including fractions of a second. When you call [`timeIntervalSince(_:)`](./date/timeintervalsince%28_%29.md), the result is positive if the parameter is earlier than the date you call the method on, and negative if the parameter is later.

```swift
let created = Date(timeIntervalSinceReferenceDate: 0)
let modified = Date(timeIntervalSinceReferenceDate: 90)

// The result is 90.0, because `created` is earlier than `modified`.
let elapsed = modified.timeIntervalSince(created)
// The result is -90.0, because `modified` is later than `created`.
let reversed = created.timeIntervalSince(modified)
```

A [`TimeInterval`](./timeinterval.md) carries no endpoints. When you need the span itself rather than only its length, use [`DateInterval`](./dateinterval.md). For more information, see [Representing spans of time with date intervals](./representing-spans-of-time-with-date-intervals.md).

### Shift a date by a number of seconds

Shifting a date starts at a point and moves it along the timeline.

Use [`addingTimeInterval(_:)`](./date/addingtimeinterval%28_%29.md) to add an exact number of seconds, such as a 30-second timeout. Pass a negative value to move to an earlier date.

```swift
let timeout = Date.now.addingTimeInterval(30)
let earlier = Date.now.addingTimeInterval(-30)
```

> 💡 **Tip**:  To add days, weeks, or months, use a [`Calendar`](./calendar.md), which defines those units. Adding 86,400 seconds and adding one day aren’t the same operation, and they differ whenever a time zone changes its offset, such as at a daylight saving transition.

### Step through dates at a fixed interval

Some tasks repeat at a regular interval, such as checking a value every 15 minutes.

Because [`Date`](./date.md) conforms to [`Strideable`](../Swift/strideable.md), it has [`advanced(by:)`](./date/advanced%28by%29.md), which adds a duration to a date, and [`distance(to:)`](./date/distance%28to%29.md), which returns the duration from a date to another date. The [`distance(to:)`](./date/distance%28to%29.md) method measures from the date you call it on to the date you pass in, so `start.distance(to: end)` returns the same value as `end.timeIntervalSince(start)`.

Striding works only when every step is a fixed number of seconds. The following code strides through one hour in 15-minute steps:

```swift
let start = Date.now
let end = start.advanced(by: 3600)

for slot in stride(from: start, to: end, by: 900) {
    _ = slot
}
```

### Convert to and from a timestamp

To save a date or send it to another system, convert it to a number of seconds from a known origin, and convert it back when you read it. Other systems can work differently, so agree on the origin explicitly. UNIX time, which counts seconds from 00:00:00 UTC on January 1, 1970, is a common choice.

```swift
let wireValue = Date.now.timeIntervalSince1970
let restored = Date(timeIntervalSince1970: wireValue)
```

Three properties give you the origins to choose between:

| Property | Known origin | Use |
| --- | --- | --- |
| [`timeIntervalSince1970`](./date/timeintervalsince1970.md) | January 1, 1970, at 00:00:00 UTC | To exchange a timestamp with another system |
| [`timeIntervalSinceReferenceDate`](./date/timeintervalsincereferencedate-swift.property.md) | January 1, 2001, at 00:00:00 UTC | To find this date’s distance from the internal reference |
| [`timeIntervalBetween1970AndReferenceDate`](./date/timeintervalbetween1970andreferencedate.md) | The offset between the two origins | To convert between them by hand |

## See Also

### Essentials
- [Representing spans of time with date intervals](./representing-spans-of-time-with-date-intervals.md)
  Create a span with a start and an end, check whether dates fall inside it, and compare it with other spans.
- [Using calendars and date components](./using-calendars-and-date-components.md)
  Create dates from fields like year, month, and day, read those fields back, and account for time zones, calendars, and week numbering.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/comparing-points-in-time-and-time-spans)*