# willUnbundle

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription.

**Availability**:
- App Store Server Notifications 2.26+

## Declaration

```
boolean willUnbundle
```

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

This field appears in [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md) only. The renewal information describes the next renewal period, so this value tells you what happens to the bundle at the next renewal date. Read [`bundleProductId`](./bundleproductid.md) to identify the bundle itself; [`autoRenewProductId`](./autorenewproductid.md) reports the product that renews, which can be either your product’s subscription or the bundle, so don’t rely on it to tell the two apart.

When the value is `true`, the subscription leaves the bundle at the next renewal date and renews as a standalone subscription at its standalone price. The customer keeps access to your content across that change, so treat the transition as a continuing subscription rather than a lapse. The [`renewalPrice`](./renewalprice.md) remains the bundle’s price even when this value is `true`. It doesn’t reflect the price of your product’s subscription that applies after unbundling.

In the renewal information, this field is what distinguishes unbundling from an ordinary cancellation. In both cases the bundle stops auto-renewing and [`autoRenewStatus`](./autorenewstatus.md) is `0` for the bundle, and no distinct [`autoRenewStatus`](./autorenewstatus.md) value indicates unbundling; only unbundling sets this field to `true`. At the notification level, the `BUNDLE_PLAN_CHANGE` [`subtype`](./subtype.md) reports the same change.

The value is `true` only while the subscription is set to leave the bundle at the next renewal date.

Customers unbundle in the subscription settings for their Apple Account.

### Follow the notifications for an unbundling

When the customer chooses to leave the bundle, the App Store sends a `DID_CHANGE_RENEWAL_STATUS` notification with the `BUNDLE_PLAN_CHANGE` [`subtype`](./subtype.md) for the bundle subscription, and this field is `true` in that notification’s renewal information.

At the renewal date, the App Store sends two more notifications: a `SUBSCRIBED` notification with the `BUNDLE_PLAN_CHANGE` subtype for the standalone subscription that begins, which reports the bundle subscription’s original transaction identifier in [`previousOriginalTransactionId`](./previousoriginaltransactionid.md); and an `EXPIRED` notification with the `BUNDLE_PLAN_CHANGE` subtype for the bundle subscription that ends, in which [`expirationIntent`](./expirationintent.md) is `6`. This field is `false` in the `EXPIRED` notification, because the bundle subscription is no longer active.

If the customer decides to stay on the bundle before the change takes effect, the App Store sends a `DID_CHANGE_RENEWAL_STATUS` notification with the `AUTO_RENEW_ENABLED` subtype, and the subscription continues to renew as part of the bundle.

> **Note**:  This field applies to subscription bundles only. A subscription suite has no standalone counterpart, so there’s nothing for the subscription to fall back to, and this field is omitted for products in a suite.

## See Also

### Bundles and suites
- [type bundleProductId](./bundleproductid.md)
  The product identifier of the bundle that includes this product.
- [type bundleSubscriptionGroupIdentifier](./bundlesubscriptiongroupidentifier.md)
  The subscription group identifier of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/willunbundle)*