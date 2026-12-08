# init(pattern:locale:)

**Framework**: Swift  
**Kind**: init  
**Role**: Initializer

Creates a time format style using the provided pattern and optional locale.

**Availability**:
- iOS 16.0+
- iPadOS 16.0+
- Mac Catalyst 16.0+
- macOS 13.0+
- tvOS 16.0+
- visionOS 1.0+
- watchOS 9.0+

## Declaration

```swift
init(pattern: Duration.TimeFormatStyle.Pattern, locale: Locale = .autoupdatingCurrent)
```

## Parameters

- `pattern`: A `Pattern` that specifies the units to include in the displayed string and the behavior of the units.
- `locale`: The `Locale` used to create the string representation of the duration. This parameter defaults to [`autoupdatingCurrent`](../../../Foundation/locale/autoupdatingcurrent.md).

## See Also

### Creating a time format style
- [static func time(pattern: Duration.TimeFormatStyle.Pattern) -> Self](../../../Foundation/formatstyle/time%28pattern%29.md)
  Returns a style for formatting a duration using a provided pattern.
- [Duration.TimeFormatStyle.Pattern](./pattern-swift.struct.md)
  The units — including hours, minutes, or seconds — and the configuration of those units, used to format a duration.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/duration/timeformatstyle/init(pattern:locale:))*