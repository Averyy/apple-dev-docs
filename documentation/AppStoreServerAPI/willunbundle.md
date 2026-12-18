# willUnbundle

**Framework**: App Store Server API  
**Kind**: typealias  
**Role**: Type

A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription.

**Availability**:
- App Store Server API 1.26+

## Declaration

```
boolean willUnbundle
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Discussion

When this value is `true`, the leaf subscription — the individual auto-renewable subscription your app contributes to the bundle — leaves the bundle at the next renewal date and renews as a standalone subscription at its standalone price. The customer keeps access to your content across that change, so treat the transition as a continuing subscription rather than a lapse. [`renewalPrice`](./renewalprice.md) remains the bundle’s price even when this value is `true`. It doesn’t reflect the leaf subscription’s price that applies after unbundling.

In the renewal information, this field is what distinguishes unbundling from an ordinary cancellation. In both cases the bundle stops auto-renewing and [`autoRenewStatus`](./autorenewstatus.md) is `0` for the bundle. No distinct [`autoRenewStatus`](./autorenewstatus.md) value indicates unbundling, but only unbundling sets this value to `true`. At the notification level, the `BUNDLE_PLAN_CHANGE` subtype reports the same change. When the bundle expires for this reason, [`expirationIntent`](./expirationintent.md) is `6`, and this field is `false` in that expiration, because the bundle subscription is no longer active.

Customers unbundle in the subscription settings for their Apple Account.

> **Note**:  This field applies to subscription bundles only. A subscription suite has no standalone counterpart, so there’s nothing for the subscription to fall back to, and this field is omitted for products in a suite. For more information about subscription bundles and suites, see [Create Bundles and Suites for auto-renewable subscriptions](https://developer.apple.com/app-store/subscriptions/bundles-and-suites/).

## See Also

### Bundles and suites
- [type bundleProductId](./bundleproductid.md)
  The product identifier of the bundle that includes this product.
- [type bundleSubscriptionGroupIdentifier](./bundlesubscriptiongroupidentifier.md)
  The subscription group identifier of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/willunbundle)*