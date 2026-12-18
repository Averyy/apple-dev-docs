# bundleOriginalTransactionId

**Framework**: App Store Server API  
**Kind**: typealias  
**Role**: Type

The transaction identifier of the original purchase of the bundle that includes this product.

**Availability**:
- App Store Server API 1.26+

## Declaration

```
string bundleOriginalTransactionId
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Discussion

[`originalTransactionId`](./originaltransactionid.md) is the original transaction identifier of your app’s subscription, and isn’t shared with any other subscription in the bundle. [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md) is the original transaction identifier of the subscription to the bundle, and every product in the same Apple Developer account reports the same value. Because it stays the same across the bundle’s renewals, it’s the value to group a bundle subscription’s transactions on, in the same way you group your app’s subscription on [`originalTransactionId`](./originaltransactionid.md).

This field is omitted when the customer purchases the product on its own, outside a bundle. Moving a subscription into or out of a bundle starts a new original transaction identifier. The bundle subscription has a different original transaction identifier from the standalone subscription it replaces when the customer upgrades into a bundle, and from the standalone subscription that begins or resumes after the customer leaves the bundle. If your server keys subscriber records on the original transaction identifier, follow [`previousOriginalTransactionId`](./previousoriginaltransactionid.md) to link those records across the change.

### Understand the scope of the identifier

This identifier is scoped to your Apple Developer account. Every product in the bundle that belongs to the same account shares one value, and products that belong to a different account have a value of their own.

Consider a bundle that includes three subscriptions, A, B, and C, where A and B belong to one Apple Developer account and C belongs to another. The transactions for A and B carry the same `bundleOriginalTransactionId`, and the transaction for C carries a different one. If you own the apps that contribute A and B, a single value groups both of their transactions for the same customer, and you never see C’s value.

The same scoping applies to a subscription suite.

> ❗ **Important**:  If you transfer an app to a different Apple Developer account, [`bundleTransactionId`](./bundletransactionid.md) and `bundleOriginalTransactionId` change, and they change for every transaction, including transactions that already exist. If your server stores either identifier, update the stored values after a transfer. [`originalTransactionId`](./originaltransactionid.md) doesn’t change.

## See Also

### Transaction identifiers
- [type originalTransactionId](./originaltransactionid.md)
  The original transaction identifier of a purchase.
- [type transactionId](./transactionid.md)
  The unique identifier for a transaction, such as an In-App Purchase, restored In-App Purchase, or subscription renewal.
- [type webOrderLineItemId](./weborderlineitemid.md)
  The unique identifier of subscription-purchase events across devices, including renewals.
- [type anyTransactionId](./anytransactionid.md)
  A type that represents an original transaction ID, transaction ID, or app transaction ID.
- [type previousOriginalTransactionId](./previousoriginaltransactionid.md)
  The previous subscription’s original transaction identifier, from before it migrated to the current subscription group.
- [type bundleTransactionId](./bundletransactionid.md)
  The unique identifier of the transaction for the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/bundleoriginaltransactionid)*