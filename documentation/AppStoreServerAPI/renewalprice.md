# renewalPrice

**Framework**: App Store Server API  
**Kind**: typealias  
**Role**: Type

The renewal price, in milliunits, of the auto-renewable subscription that renews at the next billing period.

**Availability**:
- App Store Server API 1.12+

## Declaration

```
int64 renewalPrice
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Discussion

This value represents the renewal price, in milliunits of the [`currency`](./currency.md), of the auto-renewable subscription. One unit of the currency equals 1000 milliunits.

If the next billing period includes an offer specified by the [`offerIdentifier`](../AppStoreServerNotifications/offeridentifier.md), the [`renewalPrice`](./renewalprice.md) value reflects the discount.

While a subscription renews as part of a bundle, this value is the bundle’s price. It doesn’t reflect the price of the individual auto-renewable subscription your app contributes to the bundle.

For a subscription that a customer buys as a multiseat purchase, the `renewalPrice` value is the average price per seat. To work with the price of each seat at the next renewal, use the price tiers in the renewal information’s [`RenewalMultiSeatInfo`](./renewalmultiseatinfo.md) instead.

> ❗ **Important**:  For financial and accounting purposes, use the App Store Connect reporting tools. For more information, see [Download financial reports](https://developer.apple.com/help/app-store-connect/getting-paid/download-financial-reports) and [Overview of reporting tools](https://developer.apple.com/help/app-store-connect/measure-app-performance/overview-of-reporting-tools).

To determine the storefront, use the [`storefront`](./storefront.md) value in the transaction. Don’t use the [`currency`](./currency.md) value to infer the storefront.

## See Also

### Subscription renewal and expiration
- [type autoRenewStatus](./autorenewstatus.md)
  The renewal status for an auto-renewable subscription.
- [type autoRenewProductId](./autorenewproductid.md)
  The identifier of the product that renews at the next billing period.
- [type billingPlanType](./billingplantype.md)
- [type expirationIntent](./expirationintent.md)
  The reason an auto-renewable subscription expired.
- [type expiresDate](./expiresdate.md)
  The UNIX time, in milliseconds, an auto-renewable subscription purchase expires or renews.
- [type isUpgraded](./isupgraded.md)
  The Boolean value that indicates whether the customer upgraded to another subscription.
- [type renewalBillingPlanType](./renewalbillingplantype.md)
- [type renewalDate](./renewaldate.md)
  The UNIX time, in milliseconds, when the most recent auto-renewable subscription purchase expires.
- [type status](./status.md)
  The status of an auto-renewable subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/renewalprice)*