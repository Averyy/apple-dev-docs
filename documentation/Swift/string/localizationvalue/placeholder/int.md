# String.LocalizationValue.Placeholder.int

**Framework**: Swift  
**Kind**: case  
**Role**: Case

The signed integer type, as used for replacement values with the localized string placeholder syntax.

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
case int
```

## Discussion

To insert a signed integer into a placeholder, use the syntax `\(placeholder: .int)`.

The various `String(localized:)` initializers apply a locale-appropriate `FormatStyle` to the numeric value, based on the `locale:` parameter or the `LocalizedStringResource`.

## See Also

### Placeholder types
- [String.LocalizationValue.Placeholder.uint](./uint.md)
  The unsigned integer type, as used for replacement values with the localized string placeholder syntax.
- [String.LocalizationValue.Placeholder.float](./float.md)
  The single-precision floating-point type, as used for replacement values with the localized string placeholder syntax.
- [String.LocalizationValue.Placeholder.double](./double.md)
  The double-precision floating-point type, as used for replacement values with the localized string placeholder syntax.
- [String.LocalizationValue.Placeholder.object](./object.md)
  The object type, as used for replacement values with the localized string placeholder syntax.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swift/string/localizationvalue/placeholder/int)*