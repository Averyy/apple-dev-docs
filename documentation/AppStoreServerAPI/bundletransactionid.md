# bundleTransactionId

**Framework**: App Store Server API  
**Kind**: typealias  
**Role**: Type

The unique identifier of the transaction for the bundle that includes this product.

**Availability**:
- App Store Server API 1.26+

## Declaration

```
string bundleTransactionId
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Discussion

A subscription bundle purchase creates a transaction for each leaf subscription the bundle includes, not for the bundle itself. A *leaf subscription* is the individual auto-renewable subscription your app contributes to the bundle. [`transactionId`](./transactionid.md) identifies the transaction for your app’s leaf subscription, and isn’t shared with any other leaf subscription. [`bundleTransactionId`](./bundletransactionid.md) identifies the subscription to the bundle, and every leaf subscription in the same Apple Developer account reports the same value.

Like [`transactionId`](./transactionid.md), this identifier applies to a single billing period, because the App Store creates a new transaction each time the subscription renews. To identify a bundle subscription across its renewals, use [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md).

This field is omitted when the customer purchases the product on its own, outside a bundle.

### Understand the scope of the identifier

This identifier is scoped to your Apple Developer account. Every product in the bundle that belongs to the same account shares one value, and products that belong to a different account have a value of their own. The same scoping applies to a subscription suite. For an example, and for guidance on grouping a bundle subscription’s transactions across renewals, see [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md).

> ❗ **Important**:  If you transfer an app to a different Apple Developer account, this identifier and [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md) change, and they change for every transaction, including transactions that already exist. If your server stores either identifier, update the stored values after a transfer.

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
- [type bundleOriginalTransactionId](./bundleoriginaltransactionid.md)
  The transaction identifier of the original purchase of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/bundletransactionid)*