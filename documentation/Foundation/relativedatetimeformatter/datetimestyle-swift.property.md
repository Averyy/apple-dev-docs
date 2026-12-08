# dateTimeStyle

**Framework**: Foundation  
**Kind**: property  
**Role**: Instance Property

The style to use when describing a relative date, for example “yesterday” or “1 day ago”.

**Availability**:
- iOS 13.0+
- iPadOS 13.0+
- Mac Catalyst 13.1+
- macOS 10.15+
- tvOS 13.0+
- visionOS 1.0+
- watchOS 6.0+

## Declaration

```swift
var dateTimeStyle: RelativeDateTimeFormatter.DateTimeStyle { get set }
```

```objc
@property NSRelativeDateTimeFormatterStyle dateTimeStyle;
```

## Discussion

Default is [`RelativeDateTimeFormatter.DateTimeStyle.numeric`](./datetimestyle-swift.enum/numeric.md).

```swift
let components = DateComponents(weekOfMonth: -1)
let formatter = RelativeDateTimeFormatter()
formatter.dateTimeStyle = .numeric
print(formatter.localizedString(from: components))
// Outputs:  1 week ago
```

To display relative dates using named styles, set this property to [`RelativeDateTimeFormatter.DateTimeStyle.named`](./datetimestyle-swift.enum/named.md).

```swift
let components = DateComponents(weekOfMonth: -1)
let formatter = RelativeDateTimeFormatter()
formatter.dateTimeStyle = .named
print(formatter.localizedString(from: components))
// Outputs:  last week
```

## See Also

### Configuring Formatter Options
- [var calendar: Calendar!](./calendar.md)
  The calendar to use for formatting values that don’t have an inherent calendar of their own.
- [var locale: Locale!](./locale.md)
  The locale to use when formatting the date.
- [RelativeDateTimeFormatter.DateTimeStyle](./datetimestyle-swift.enum.md)
  A type that represents the style to use when formatting relative dates, such as “1 week ago” or “last week”.
- [var unitsStyle: RelativeDateTimeFormatter.UnitsStyle](./unitsstyle-swift.property.md)
  The style to use when formatting the quantity or the name of the unit, such as “1 day ago” or “one day ago”.
- [RelativeDateTimeFormatter.UnitsStyle](./unitsstyle-swift.enum.md)
  A type that represents the style to use when formatting the units of relative dates.
- [var formattingContext: Formatter.Context](./formattingcontext.md)
  A description of where the formatted string will appear, allowing the formatter to capitalize the output appropriately.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/relativedatetimeformatter/datetimestyle-swift.property)*