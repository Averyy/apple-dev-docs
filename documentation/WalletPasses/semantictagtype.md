# SemanticTagType

**Framework**: Wallet Passes  
**Kind**: dictionary  
**Role**: Object

A compilation of data object types for semantic tags.

**Availability**:
- iOS 12.0+
- iPadOS 12.0+
- watchOS 5.0+

## Declaration

```
object SemanticTagType
```

## Topics

### Using semantic tag data types
- [object SemanticTagType.CurrencyAmount](./semantictagtype/currencyamount-data.dictionary.md)
  An object that represents an amount of money and type of currency.
- [object SemanticTagType.EventDateInfo](./semantictagtype/eventdateinfo-data.dictionary.md)
  An object that represents a date for an event.
- [object SemanticTagType.Location](./semantictagtype/location-data.dictionary.md)
  An object that represents the coordinates of a location.
- [object SemanticTagType.PersonNameComponents](./semantictagtype/personnamecomponents-data.dictionary.md)
  An object that represents the parts of a person’s name.
- [object SemanticTagType.Seat](./semantictagtype/seat-data.dictionary.md)
  An object that represents the identification of a seat for a transit journey or an event.
- [object SemanticTagType.WifiNetwork](./semantictagtype/wifinetwork-data.dictionary.md)
  An object that contains information required to connect to a Wi-Fi network. Optionally, this object may contain keys required to perform authentication with captive portal.

## Properties

- `currencyAmount` (SemanticTagType.CurrencyAmount): An object that represents an amount of money and type of currency.
- `eventDateInfo` (SemanticTagType.EventDateInfo): An object that represents a date for an event.
- `location` (SemanticTagType.Location): An object that represents the coordinates of a location.
- `personNameComponents` (SemanticTagType.PersonNameComponents): An object that represents the parts of a person’s name.
- `seat` (SemanticTagType.Seat): An object that represents the identification of a seat for a transit journey or an event.
- `wifiNetwork` (SemanticTagType.WifiNetwork): An object that contains information required to connect to a WiFi network.

## See Also

### Boarding passes
- [Creating dynamic airline boarding passes by using semantic tags](./creating-dynamic-airline-boarding-passes-by-using-semantic-tags.md)
  Provide live and interactive passenger information by adding machine-readable data to boarding passes.
- [object Pass.BoardingPass](./pass/boardingpass-data.dictionary.md)
  An object that represents the groups of fields that display the information for a boarding pass.
- [object SemanticTags](./semantictags.md)
  An object that contains machine-readable metadata the system uses to offer a pass and suggest related actions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/walletpasses/semantictagtype)*