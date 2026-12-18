# price

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The price of the Apple In-App Purchase that the system records in the transaction.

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
@backDeployed(before: iOS 17.2, macOS 14.2, tvOS 17.2, watchOS 10.2, visionOS 1.1)
var price: Decimal? { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Managing the life cycle of multiseat subscriptions](../managing-the-life-cycle-of-multiseat-subscriptions.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)

## Discussion

This value represents the price of the Apple In-App Purchase, in units of the [`currency`](./currency.md), that the system records in the transaction. The [`price`](./price.md) value reflects all of the following:

- The price you configured in App Store Connect, which the system records on the purchase date ([`purchaseDate`](./purchasedate.md)).
- The discount from a subscription offer in the [`offer`](./offer-swift.property.md) property, if the transaction includes an offer.
- The [`purchasedQuantity`](./purchasedquantity.md) of a consumable Apple In-App Purchase. The price value shows the total amount of the transaction for the quantity that the customer purchased.

For a multiseat subscription, the value is the average price per seat, not the total. To get the amount the transaction charged for its seats, use the price tiers in [`multiSeatInfo`](./multiseatinfo-swift.property.md).

> ❗ **Important**:  For financial and accounting purposes, use the App Store Connect reporting tools. For more information, see [Download financial reports](https://developer.apple.com/help/app-store-connect/getting-paid/download-financial-reports) and [Overview of reporting tools](https://developer.apple.com/help/app-store-connect/measure-app-performance/overview-of-reporting-tools).

The decoded payloads of [`jwsRepresentation`](../verificationresult/jwsrepresentation-21vgo.md) and the [`JWSTransaction`](../../AppStoreServerAPI/jwstransaction.md) strings from the App Store server APIs contain [`price`](../../AppStoreServerAPI/price.md) fields specified in *milliunits* of the currency. StoreKit represents the [`price`](./price.md) value in *units* of the currency. Take care not to confuse these two representations when working with both APIs.

You configure prices in App Store Connect. For more information, see [Set a price for an Apple In-App Purchase](https://developer.apple.com/help/app-store-connect/manage-in-app-purchases/set-a-price-for-an-in-app-purchase).

## See Also

### Getting the product price and currency
- [var currency: Locale.Currency?](./currency.md)
  The currency of the price of the product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/price)*