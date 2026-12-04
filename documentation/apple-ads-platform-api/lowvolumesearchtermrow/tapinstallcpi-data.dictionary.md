# LowVolumeSearchTermRow.TapInstallCPI

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Average cost per tap-through install.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object LowVolumeSearchTermRow.TapInstallCPI
```

## Discussion

Average cost per tap-through install (`localSpend` divided by `tapInstalls`), expressed as a `Money` object. `null` when `tapInstalls` is 0.

See [`LowVolumeSearchTermRow`](../lowvolumesearchtermrow.md) for the full field reference.

See also [`Money`](../money.md) for the amount and currency structure.

## Properties

- `currency` (string): The ISO 4217 currency code (for example, `"USD"`, `"EUR"`). Matches the ad account’s currency.
- `amount` (string) *(required)*: The monetary amount as a decimal string (for example, `"4.20"`), represented as a string to preserve decimal precision.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/lowvolumesearchtermrow/tapinstallcpi-data.dictionary)*