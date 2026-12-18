# bundleTransactionId

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The unique identifier of the transaction for the bundle that includes this product.

**Availability**:
- App Store Server Notifications 2.26+

## Declaration

```
string bundleTransactionId
```

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

A subscription bundle purchase creates a transaction for each product the bundle includes, not for the bundle itself. [`transactionId`](./transactionid.md) identifies the transaction for your product, and this field identifies the bundle purchase that the transaction belongs to. The two values refer to different things: one to your product, and one to the bundle that includes it.

Like [`transactionId`](./transactionid.md), this identifier applies to a single billing period, because the App Store creates a new transaction each time the subscription renews. To identify a bundle subscription across its renewals, use [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md).

A subscription suite populates this field the same way. The suite is the only product the customer can purchase, and one suite purchase produces a transaction in every participating app, each for that app’s own service-only product; every one of those transactions carries the same value for the suite purchase they belong to. [`transactionId`](./transactionid.md) identifies the transaction for your product, and [`bundleProductId`](./bundleproductid.md) and [`bundleSubscriptionGroupIdentifier`](./bundlesubscriptiongroupidentifier.md) identify the suite the customer purchased and the suite’s subscription group.

This field is omitted when the customer purchases the product on its own, outside a bundle.

### Understand the scope of the identifier

This identifier is scoped to your Apple developer account. Every product in the bundle that belongs to the same account shares one value, and products that belong to a different account have a value of their own. The same scoping applies to a subscription suite. For an example, and for guidance on grouping a bundle subscription’s transactions across renewals, see [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md).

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
- [type bundleOriginalTransactionId](./bundleoriginaltransactionid.md)
  The transaction identifier of the original purchase of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/bundletransactionid)*