# unitsStyle

**Framework**: Foundation  
**Kind**: property  
**Role**: Instance Property

The style to use when formatting the quantity or the name of the unit, such as “1 day ago” or “one day ago”.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 15.0+
- visionOS 1.0+
- watchOS 8.0+

## Declaration

```swift
var unitsStyle: Date.RelativeFormatStyle.UnitsStyle
```

## Discussion

Express relative date format units in either [`wide`](./unitsstyle-swift.struct/wide.md), [`narrow`](./unitsstyle-swift.struct/narrow.md), [`abbreviated`](./unitsstyle-swift.struct/abbreviated.md), or [`spellOut`](./unitsstyle-swift.struct/spellout.md) styles. For example:

```swift
if let past = Calendar.current.date(byAdding: .day, value: -14, to: Date()) {
    past.formatted(.relative(presentation: .named, unitsStyle: .wide)) // "2 weeks ago"
    past.formatted(.relative(presentation: .named, unitsStyle: .narrow)) // "2 wk. ago"
    past.formatted(.relative(presentation: .named, unitsStyle: .abbreviated)) // "2 wk. ago"
    past.formatted(.relative(presentation: .named, unitsStyle: .spellOut)) // "two weeks ago"
}
```

## See Also

### Modifying a Relative Date Format Style
- [var presentation: Date.RelativeFormatStyle.Presentation](./presentation-swift.property.md)
  Specifies the style to use when describing a relative date, such as “1 day ago” or “yesterday”.
- [var calendar: Calendar](./calendar.md)
  The calendar to use when formatting relative dates.
- [var capitalizationContext: FormatStyleCapitalizationContext](./capitalizationcontext.md)
  The capitalization context to use when formatting the relative dates.
- [var locale: Locale](./locale.md)
  The locale to use when formatting the relative date.
- [func locale(Locale) -> Date.RelativeFormatStyle](./locale%28_%29.md)
  Modifies the relative date format style to use the specified locale.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundation/date/relativeformatstyle/unitsstyle-swift.property)*