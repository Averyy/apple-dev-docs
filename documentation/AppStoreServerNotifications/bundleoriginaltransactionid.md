# bundleOriginalTransactionId

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The transaction identifier of the original purchase of the bundle that includes this product.

**Availability**:
- App Store Server Notifications 2.26+

## Declaration

```
string bundleOriginalTransactionId
```

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

[`originalTransactionId`](./originaltransactionid.md) is the original transaction identifier of your product’s subscription, which is what the notification describes, and isn’t shared with any other product in the bundle. [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md) is the original transaction identifier of the subscription to the bundle, and every product in the same Apple developer account reports the same value. Because it stays the same across the bundle’s renewals, it’s the value to group a bundle subscription’s transactions on, in the same way you group your product’s subscription on [`originalTransactionId`](./originaltransactionid.md).

The App Store sends notifications for each subscription — that is, for each [`originalTransactionId`](./originaltransactionid.md). If you own more than one product in the same bundle, you receive a separate notification for each of those subscriptions, and [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md) is what identifies them as parts of one bundle purchase.

Group a subscription suite’s transactions on [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md) in the same way, and read [`bundleProductId`](./bundleproductid.md) to identify the suite the customer purchased.

This field is omitted when the customer purchases the product on its own, outside a bundle or a suite.

### Understand the scope of the identifier

This identifier is scoped to your Apple developer account. Every product in the bundle that belongs to the same account shares one value, and products that belong to a different account have a value of their own.

Consider a bundle that includes three subscriptions, A, B, and C, where A and B belong to one Apple developer account and C belongs to another. The transactions for A and B carry the same `bundleOriginalTransactionId`, and the transaction for C carries a different one. If you own the apps that contribute A and B, a single value groups both of their transactions for the same customer, and you never see C’s value.

The same scoping applies to a subscription suite.

> ❗ **Important**:  A customer gets a new original transaction identifier when they move into or out of a bundle, because the bundle and your product’s standalone subscription are in different subscription groups, and each has its own original transaction identifier. The identifier for the subscription they leave doesn’t change; the subscription they move to has a new one. If your server keys subscriber records on the original transaction identifier, follow [`previousOriginalTransactionId`](./previousoriginaltransactionid.md) to link the two records. This doesn’t apply to a subscription suite, which has no standalone counterpart to move into or out of.

## See Also

### Transaction identifiers
- [type originalTransactionId](./originaltransactionid.md)
  The original transaction identifier of a purchase.
- [type transactionId](./transactionid.md)
  The unique identifier for a transaction, such as an In-App Purchase, restored purchase, or subscription renewal.
- [type webOrderLineItemId](./weborderlineitemid.md)
  The unique identifier of subscription purchase events across devices, including subscription renewals.
- [type previousOriginalTransactionId](./previousoriginaltransactionid.md)
  The original transaction identifier of the subscription that this subscription replaces.
- [type bundleTransactionId](./bundletransactionid.md)
  The unique identifier of the transaction for the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/bundleoriginaltransactionid)*