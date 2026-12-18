# previousOriginalTransactionId

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The original transaction identifier of the subscription that this subscription replaces.

**Availability**:
- App Store Server Notifications 2.16+

## Declaration

```
string previousOriginalTransactionId
```

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

[`originalTransactionId`](./originaltransactionid.md) normally stays the same for the life of a subscription, which is why servers commonly key subscriber records on it. Some changes replace a subscription with a new one that has a new original transaction identifier, and this field reports the identifier of the subscription that the new one replaces, so you can connect it to the record you already have.

For subscription bundles, the App Store populates this field in two cases: a customer upgrades from a standalone subscription into a subscription bundle, or a customer leaves a bundle and keeps your product’s standalone subscription.

### Recognize an upgrade into a bundle

When a customer who subscribes to your product on its own upgrades into a subscription bundle that includes it, the bundle subscription has a different original transaction identifier from the standalone subscription it replaces. This field reports the standalone subscription’s identifier. The upgrade transaction arrives in a `SUBSCRIBED` notification with the `BUNDLE_PLAN_CHANGE` subtype. The App Store refunds and revokes the standalone transaction at the same time and sets its [`revocationReason`](./revocationreason.md) to `2`.

### Recognize a subscription leaving a bundle

When a customer leaves a bundle and keeps your product’s subscription, the standalone subscription that begins at the next renewal date has a different original transaction identifier from the bundle subscription. This field reports the bundle subscription’s identifier. The bundle leaving transaction also arrives in a `SUBSCRIBED` notification with the `BUNDLE_PLAN_CHANGE` subtype. While the change is pending, [`willUnbundle`](./willunbundle.md) is `true` for the bundle subscription; when the bundle expires, its [`expirationIntent`](./expirationintent.md) is `6`.

### Link the customer’s records across the change

If your server keys subscriber records on [`originalTransactionId`](./originaltransactionid.md), follow this field to keep those records intact. Read it on the subscription that carries it, look up the record for the previous identifier, and continue that record instead of creating a second one. Storing both identifiers on the record also lets you match notifications that arrive later for either subscription.

> ❗ **Important**:  Don’t treat a subscription that carries this field as a new subscriber. In each of these cases, the customer moves from one subscription to another without losing access to your content.

The App Store populates this field only on the first transaction of the subscription that replaces another one. Every renewal that follows omits it, as does any subscription that doesn’t replace another one — including a plan change between two bundles in the same bundle subscription group, which keeps the same original transaction identifier.

For the identifier of the bundle itself, rather than of your product’s subscription, see [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md).

## See Also

### Transaction identifiers
- [type originalTransactionId](./originaltransactionid.md)
  The original transaction identifier of a purchase.
- [type transactionId](./transactionid.md)
  The unique identifier for a transaction, such as an In-App Purchase, restored purchase, or subscription renewal.
- [type webOrderLineItemId](./weborderlineitemid.md)
  The unique identifier of subscription purchase events across devices, including subscription renewals.
- [type bundleTransactionId](./bundletransactionid.md)
  The unique identifier of the transaction for the bundle that includes this product.
- [type bundleOriginalTransactionId](./bundleoriginaltransactionid.md)
  The transaction identifier of the original purchase of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/previousoriginaltransactionid)*