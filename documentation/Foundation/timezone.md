# TimeZone

**Framework**: Foundation  
**Kind**: struct  
**Role**: Structure

Information about standard time conventions associated with a specific geopolitical region.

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
struct TimeZone
```

## Mentions

- [Using calendars and date components](./using-calendars-and-date-components.md)

## Overview

`TimeZone` defines the behavior of a time zone. Time zone values represent geopolitical regions. Consequently, these values have names for these regions. Time zone values also represent a temporal offset, either plus or minus, from Greenwich Mean Time (GMT) and an abbreviation (such as PST for Pacific Standard Time).

`TimeZone` provides two static functions to get time zone values: `current` and `autoupdatingCurrent`. The `autoupdatingCurrent` time zone automatically tracks updates made by the user.

Note that time zone database entries such as “America/Los_Angeles” are IDs, not names. An example of a time zone name is “Pacific Daylight Time”. Although many `TimeZone` functions include the word “name”, they refer to IDs.

Cocoa does not provide any API to change the time zone of the computer, or of other applications.

## Topics

### Getting the Current Time Zone
- [static var autoupdatingCurrent: TimeZone](./timezone/autoupdatingcurrent.md)
  The time zone currently used by the system, automatically updating to the user’s current preference.
- [static var current: TimeZone](./timezone/current.md)
  The time zone currently used by the system.
### Creating a Time Zone
- [init?(secondsFromGMT: Int)](./timezone/init%28secondsfromgmt%29.md)
  Returns a time zone initialized with a specific number of seconds from GMT.
- [static var knownTimeZoneIdentifiers: [String]](./timezone/knowntimezoneidentifiers.md)
  Returns an array of strings listing the identifier of all the time zones known to the system.
- [static var abbreviationDictionary: [String : String]](./timezone/abbreviationdictionary.md)
  Returns the mapping of abbreviations to time zone identifiers.
### Getting Time Zone Information
- [var identifier: String](./timezone/identifier.md)
  The geopolitical region identifier that identifies the time zone.
- [func abbreviation(for: Date) -> String?](./timezone/abbreviation%28for%29.md)
  Returns the abbreviation for the time zone at a given date.
- [func secondsFromGMT(for: Date) -> Int](./timezone/secondsfromgmt%28for%29.md)
  The current difference in seconds between the time zone and Greenwich Mean Time.
- [static var timeZoneDataVersion: String](./timezone/timezonedataversion.md)
  Returns the time zone data version.
### Working with Daylight Savings
- [func isDaylightSavingTime(for: Date) -> Bool](./timezone/isdaylightsavingtime%28for%29.md)
  Returns a Boolean value that indicates whether the receiver uses daylight saving time at a given date.
- [func daylightSavingTimeOffset(for: Date) -> TimeInterval](./timezone/daylightsavingtimeoffset%28for%29.md)
  Returns the daylight saving time offset for a given date.
- [var nextDaylightSavingTimeTransition: Date?](./timezone/nextdaylightsavingtimetransition.md)
  The date of the next (after the current instant) daylight saving time transition for the time zone.
- [func nextDaylightSavingTimeTransition(after: Date) -> Date?](./timezone/nextdaylightsavingtimetransition%28after%29.md)
  Returns the next daylight saving time transition after a given date.
### Describing Time Zones
- [func localizedName(for: TimeZone.NameStyle, locale: Locale?) -> String?](./timezone/localizedname%28for,locale%29.md)
  Returns the name of the receiver localized for a given locale.
### Working with notification messages
- [TimeZone.SystemTimeZoneDidChangeMessage](./timezone/systemtimezonedidchangemessage.md)
  A message the system sends when the system time zone changes.
### Using Reference Types
- [class NSTimeZone](./nstimezone.md)
  Information about standard time conventions associated with a specific geopolitical region.
### Initializers
- [init?(abbreviation: String)](./timezone/init%28abbreviation%29.md)
  Returns a time zone identified by a given abbreviation.
- [init?(identifier: String)](./timezone/init%28identifier%29.md)
  Returns a time zone initialized with a given identifier.
### Type Aliases
- [typealias NameStyle](./timezone/namestyle.md)
### Type Properties
- [static var gmt: TimeZone](./timezone/gmt.md)

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [CustomDebugStringConvertible](../Swift/customdebugstringconvertible.md)
- [CustomReflectable](../Swift/customreflectable.md)
- [CustomStringConvertible](../Swift/customstringconvertible.md)
- [Decodable](../Swift/decodable.md)
- [Encodable](../Swift/encodable.md)
- [Equatable](../Swift/equatable.md)
- [Escapable](../Swift/escapable.md)
- [Hashable](../Swift/hashable.md)
- [ReferenceConvertible](./referenceconvertible.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Calendrical Calculations
- [struct DateComponents](./datecomponents.md)
  A date or time specified in terms of units (such as year, month, day, hour, and minute) to be evaluated in a calendar system and time zone.
- [struct Calendar](./calendar.md)
  A definition of the relationships between calendar units and absolute points in time, providing features for calculation and comparison of dates.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/timezone)*