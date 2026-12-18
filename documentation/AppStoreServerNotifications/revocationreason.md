# revocationReason

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The reason that the App Store refunded the transaction or revoked it from Family Sharing.

**Availability**:
- App Store Server Notifications 2.0+

## Declaration

```
int32 revocationReason
```

## Possible Values

- `0`: The App Store refunded the transaction for other reasons, for example, an accidental purchase.
- `1`: The App Store refunded the transaction due to an actual or perceived issue within your app.
- `2`: The App Store refunded the transaction because the customer upgraded to a subscription bundle that includes this product.

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

For Family Sharing transactions, the revocation reason value is `0` if the customer leaves the family group or the owner stops sharing. If the purchaser of a Family Sharing transaction receives a refund, the revocation reason for Family Sharing transactions matches the value of the purchaser’s revocation reason. For more information, see [Supporting Family Sharing in your app](../StoreKit/supporting-family-sharing-in-your-app.md).

### Recognize an upgrade into a bundle

When a customer who already subscribes to your auto-renewable subscription upgrades into a subscription bundle that includes it, the App Store refunds and revokes the transaction for the standalone purchase and sets a revocation reason of `2` on it. The App Store sends a `REFUND` notification with the `BUNDLE_PLAN_CHANGE` subtype for that revocation.

The customer didn’t cancel and didn’t request a refund. A new transaction for the same [`productId`](./productid.md), one that carries [`bundleProductId`](./bundleproductid.md), replaces the revoked transaction, and the customer’s access continues without interruption. That transaction arrives in a `SUBSCRIBED` notification with the `BUNDLE_PLAN_CHANGE` subtype and reports the standalone subscription’s original transaction identifier in [`previousOriginalTransactionId`](./previousoriginaltransactionid.md).

> ❗ **Important**:  A revocation reason of `2` isn’t a refund the customer requested. A server that ends a customer’s access whenever it sees a transaction that has a [`revocationDate`](./revocationdate.md) cuts off a customer who just upgraded. Check for revocation reason `2`, and keep the entitlement in place for the replacement transaction that reports [`bundleProductId`](./bundleproductid.md).

A revocation reason of `2` applies to subscription bundles only. A subscription suite has no standalone counterpart for the customer to upgrade from, so a suite purchase never produces this revocation reason.

## See Also

### Revocations
- [type revocationDate](./revocationdate.md)
  The UNIX time, in milliseconds, that the App Store refunded the transaction or revoked it from Family Sharing.
- [type revocationPercentage](./revocationpercentage.md)
  The percentage, in milliunits, of the transaction that the App Store has refunded or revoked.
- [type revocationType](./revocationtype.md)
  The type of the refund or revocation that applies to the transaction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/revocationreason)*