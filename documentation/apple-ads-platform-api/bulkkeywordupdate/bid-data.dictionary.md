# BulkKeywordUpdate.Bid

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

The updated keyword-level bid amount for a bulk keyword update item.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object BulkKeywordUpdate.Bid
```

## Discussion

The updated keyword-level bid amount for a bulk keyword update item, expressed as a `Money` object. Both `amount` and `currency` are required when you send it. It overrides the ad group’s default bid for this keyword. This bid isn’t used with Maximize Conversions bid strategy campaigns.

See [`BulkKeywordUpdate`](../bulkkeywordupdate.md) for the full field reference.

## Properties

- `currency` (string): The ISO 4217 currency code (for example, `"USD"`, `"EUR"`). Must match the ad account’s currency.
- `amount` (string) *(required)*: The monetary amount as a decimal string (for example, `"10.00"`), represented as a string to preserve decimal precision.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/bulkkeywordupdate/bid-data.dictionary)*