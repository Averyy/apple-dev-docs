# Using calendars and date components

**Framework**: Foundation  
**Role**: Article

Create dates from fields like year, month, and day, read those fields back, and account for time zones, calendars, and week numbering.

## Overview

A [`Date`](./date.md) is a point on a timeline. It has no day, month, or hour of its own. A [`Calendar`](./calendar.md) introduces those concepts: it defines which day, month, and year a point in time falls on. Foundation supports many calendars in real-world use, such as Gregorian, Hebrew, Japanese, and several flavors of Islamic calendars, each of which employs different systems for tracking months, days, and years.

The [`DateComponents`](./datecomponents.md) type holds fields like year, month, day, hour, minute, and second. You can use a [`DateComponents`](./datecomponents.md) instance to create a [`Date`](./date.md) by populating whichever fields you’re interested in and leaving the others empty. Beyond these, you provide two other inputs: the calendar and the time zone it works in. You need all of these to represent dates in a consistent and accurate way.

By using calendars and date components, you can do the following:

- Ensure that arbitrary combinations of month/day/year are valid in a given calendar
- Handle differences in date and time values resulting from time zone differences
- Account for changes caused by daylight saving time and other time-keeping rules
- Perform week-of-year calculations that differ by calendar

## Choose a calendar to work in

Often, you want to work with the calendar currently used by the person running your app. You can get this from the [`Calendar`](./calendar.md) type’s [`current`](./calendar/current.md) property:

```swift
let calendar = Calendar.current
```

The [`current`](./calendar/current.md) calendar doesn’t track changes the person makes to their preferences. To pick up those changes while your app runs, use [`autoupdatingCurrent`](./calendar/autoupdatingcurrent.md) instead.

To create a specific calendar, use [`init(identifier:)`](./calendar/init%28identifier%29.md) with a case of [`Calendar.Identifier`](./calendar/identifier-swift.enum.md), like [`Calendar.Identifier.gregorian`](./calendar/identifier-swift.enum/gregorian.md) or [`Calendar.Identifier.iso8601`](./calendar/identifier-swift.enum/iso8601.md). A calendar also carries a [`timeZone`](./calendar/timezone.md), because a given moment in time could have different values for the various calendar fields in different time zones. If it’s Tuesday in Toronto, it might already be Wednesday in Tokyo. The following code creates a Gregorian calendar, then builds a [`TimeZone`](./timezone.md) from the identifier of a region, `America/New_York`:

```swift
var calendar = Calendar(identifier: .gregorian)
guard let newYork = TimeZone(identifier: "America/New_York") else { return }
calendar.timeZone = newYork
```

## Create a date from a year, month, and day

With a [`Calendar`](./calendar.md) and a [`DateComponents`](./datecomponents.md) instance, you can create a [`Date`](./date.md) by providing whatever components of the date you know, like year, month, and day, plus hours and minutes if you have them. You can work in either order: set the calendar property of a date components instance, or pass the date components to a calendar. Either way, you get the same [`Date`](./date.md).

For the first approach, instantiate a [`DateComponents`](./datecomponents.md) value with whichever fields you have, leaving the others blank. Then set its [`calendar`](./datecomponents/calendar.md) property. A calendar defines what the date components mean, so the components instance needs a calendar for creating a [`Date`](./date.md) to make sense. Then retrieve the [`date`](./datecomponents/date.md) property to compute the date from the date components instance.

To start with a calendar instead, call the calendar’s [`date(from:)`](./calendar/date%28from%29.md) method, passing in a [`DateComponents`](./datecomponents.md) instance, initialized with whatever fields you know. The following example shows both approaches, creating `date` by reading the date components’ [`date`](./datecomponents/date.md) property, and `same` by passing the date components to the calendar’s [`date(from:)`](./calendar/date%28from%29.md) method:

```swift
let calendar = Calendar(identifier: .gregorian)
let components = DateComponents(calendar: calendar, year: 2026, month: 3, day: 5,
                                hour: 14, minute: 30)

if let date = components.date {
    let hour = calendar.component(.hour, from: date)    // 14
}
let same = calendar.date(from: components)
```

Both `date` and `same` are optional [`Date`](./date.md) values, because the combination of date components and calendar might be invalid.

## Check that fields describe a real date

When someone using your app enters values for date fields, verify that they represent a valid date before trying to create a [`Date`](./date.md) from them, because a set of fields can name a date that doesn’t exist. The [`DateComponents`](./datecomponents.md) method [`isValidDate(in:)`](./datecomponents/isvaliddate%28in%29.md) answers whether the fields describe a date that exists in the calendar you pass.

The following code checks February 31, which doesn’t exist in the Gregorian calendar, where February has at most 29 days:

```swift
let calendar = Calendar(identifier: .gregorian)

let typed = DateComponents(year: 2026, month: 2, day: 31)
let isTypedReal = typed.isValidDate(in: calendar)       // false
```

As expected, this sets `isTypedReal` to `false` for February 31. You can also use this approach to catch more subtle calendar behaviors, like this:

```swift
let calendar = Calendar(identifier: .gregorian)
var components = DateComponents(year: 2000, month: 2, day: 29)
let was2000ALeapYear = components.isValidDate(in: calendar) // true
components.year = 2100
let will2100BeALeapYear = components.isValidDate(in: calendar) // false
```

February 29 exists in the year 2000, but not in 2100, because of the Gregorian calendar’s rule that years divisible by 4 are leap years unless they’re also divisible by 100 and not divisible by 400.

## Read the fields of a date

You can also use a [`Calendar`](./calendar.md) to pull out the fields you want from a [`Date`](./date.md). When you start with a calendar and a date like this, you call the calendar’s [`dateComponents(_:from:)`](./calendar/datecomponents%28_,from%29.md) method with a set of [`Calendar.Component`](./calendar/component.md) values describing the fields you’re interested in. The method returns a [`DateComponents`](./datecomponents.md) value with only those fields set. If you’re only interested in a single field, call the calendar’s [`component(_:from:)`](./calendar/component%28_,from%29.md) method with a single [`Calendar.Component`](./calendar/component.md) value to get that field back as an `Int`. The following example shows both approaches:

```swift
let calendar = Calendar(identifier: .gregorian)
guard let date = DateComponents(calendar: calendar, year: 2026, month: 3, day: 5,
                                hour: 14, minute: 30).date else { return }

let parts = calendar.dateComponents([.year, .month, .day], from: date)
// parts.year == 2026, parts.month == 3, parts.day == 5

let weekday = calendar.component(.weekday, from: date)   // 5
```

In the Gregorian calendar, the [`Calendar.Component.weekday`](./calendar/component/weekday.md) units are the numbers 1 through 7, where 1 is Sunday, so the 5 returned for March 5, 2026 is a Thursday.

## Get the first moment of a day

The beginning of a day has subtleties in some calendars that setting the time to midnight yourself doesn’t account for. Instead, ask the calendar for the start of the day. This value is correct on days that don’t have midnight and on days that aren’t 24 hours long.

The [`startOfDay(for:)`](./calendar/startofday%28for%29.md) method returns the first moment of the day in the calendar’s time zone. This method returns a `Date` that represents the first instant of the parameter’s date value. If there are two midnights on that date, it returns the first; if there are no midnights, the return value is the first instant that does exist on that date.

The following example finds the start of two consecutive days in the `America/New_York` time zone and measures the time between them with [`timeIntervalSince(_:)`](./date/timeintervalsince%28_%29.md):

```swift
guard let newYork = TimeZone(identifier: "America/New_York") else { return }
var calendar = Calendar(identifier: .gregorian)
calendar.timeZone = newYork

guard let noon = DateComponents(calendar: calendar, year: 2026, month: 3, day: 8,
                                hour: 12).date,
      let nextNoon = DateComponents(calendar: calendar, year: 2026, month: 3, day: 9,
                                    hour: 12).date else { return }

let start = calendar.startOfDay(for: noon)
let nextStart = calendar.startOfDay(for: nextNoon)
let seconds = nextStart.timeIntervalSince(start)        // 82800
```

March 8, 2026 was the day the clocks went forward in the `America/New_York` time zone, so the day lasts 23 hours, or 82,800 seconds. Adding 86,400 seconds and adding one day therefore give different results.

## Read a date’s fields in another time zone

One point in time has different field values in different time zones. To read them in another time zone, pass that time zone to the calendar without changing the calendar’s own [`timeZone`](./calendar/timezone.md).

The [`dateComponents(in:from:)`](./calendar/datecomponents%28in,from%29.md) method overrides the calendar’s time zone for that call and returns all the fields. The following code builds a date from UTC fields, then reads it in New York and in Auckland:

```swift
guard let newYorkTimeZone = TimeZone(identifier: "America/New_York"),
      let aucklandTimeZone = TimeZone(identifier: "Pacific/Auckland"),
      let utcTimeZone = TimeZone(identifier: "UTC") else { return }

var calendar = Calendar(identifier: .gregorian)
calendar.timeZone = newYorkTimeZone
var utcCalendar = Calendar(identifier: .gregorian)
utcCalendar.timeZone = utcTimeZone

guard let date = DateComponents(calendar: utcCalendar, year: 2026, month: 3, day: 5,
                                hour: 22).date else { return }

let here = calendar.dateComponents([.day, .hour], from: date)               // day 5, hour 17
let there = calendar.dateComponents(in: aucklandTimeZone, from: date)       // day 6, hour 11
```

It’s still March 5 in New York when it’s already March 6 in Auckland, so the two zones differ about the day, not only the hour.

## Read a date’s fields in another calendar

Different calendars have different values for their various fields, and this may differ from what you expect, particularly if the person using your app uses a different calendar than you do. When presenting data to them, use their preferred calendar, which the [`Calendar`](./calendar.md) property [`current`](./calendar/current.md) provides. Construct calendars from identifiers only when your app depends on reasoning about dates and calendar components in a stable way.

The following code reads the year of one point in time through a Gregorian and a Hebrew calendar. See [`Calendar.Identifier`](./calendar/identifier-swift.enum.md) for the calendars you can create:

```swift
let gregorian = Calendar(identifier: .gregorian)
let hebrew = Calendar(identifier: .hebrew)
guard let date = DateComponents(calendar: gregorian, year: 2026, month: 3, day: 5,
                                hour: 12).date else { return }

let gregorianYear = gregorian.component(.year, from: date)   // 2026
let hebrewYear = hebrew.component(.year, from: date)         // 5786
```

The same point in time is year 2026 in the Gregorian calendar and year 5786 in the Hebrew calendar.

## Find the week of the year

Near the new year, the week-numbering year can differ from the calendar year, and the calendar’s week rules change the result. To find the correct week of the year, request the week number together with the week-numbering year. For details on ISO week numbering, see [`yearForWeekOfYear`](./datecomponents/yearforweekofyear.md).

The following code reads January 1, 2027 through an ISO 8601 calendar and through a Gregorian calendar with a US locale:

```swift
let iso = Calendar(identifier: .iso8601)
var us = Calendar(identifier: .gregorian)
us.locale = Locale(identifier: "en_US")
guard let date = DateComponents(calendar: us, year: 2027, month: 1, day: 1,
                                hour: 12).date else { return }

let isoParts = iso.dateComponents([.weekOfYear, .yearForWeekOfYear], from: date)
// week 53, year 2026
let usParts = us.dateComponents([.weekOfYear, .yearForWeekOfYear], from: date)
// week 1, year 2027
```

The same day belongs to week 53 of 2026 in the ISO calendar and to week 1 of 2027 in the Gregorian calendar with a US locale.

## See Also

### Essentials
- [Comparing points in time and time spans](./comparing-points-in-time-and-time-spans.md)
  Order events, measure the spans between them, and convert a date to a number using its position on a timeline.
- [Representing spans of time with date intervals](./representing-spans-of-time-with-date-intervals.md)
  Create a span with a start and an end, check whether dates fall inside it, and compare it with other spans.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/using-calendars-and-date-components)*