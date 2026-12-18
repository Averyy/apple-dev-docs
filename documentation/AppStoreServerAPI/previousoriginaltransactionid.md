# previousOriginalTransactionId

**Framework**: App Store Server API  
**Kind**: typealias  
**Role**: Type

The previous subscription’s original transaction identifier, from before it migrated to the current subscription group.

**Availability**:
- App Store Server API 1.0+

## Declaration

```
string previousOriginalTransactionId
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Discussion

[`originalTransactionId`](./originaltransactionid.md) stays the same for the life of a subscription. Some events don’t change that identifier — they create a *new* subscription in a different subscription group, and this field carries the previous subscription’s [`originalTransactionId`](./originaltransactionid.md) so you can link the new one to the record you already have.

Because these are separate subscriptions, both can be active at the same time, or at different times.

The App Store sets this field in several situations, including:

- A customer upgrades a standalone subscription into a subscription bundle. The bundle subscription is new, and this field reports the standalone subscription’s [`originalTransactionId`](./originaltransactionid.md). See [`bundleProductId`](./bundleproductid.md).
- A customer unbundles. The standalone subscription that begins or resumes is separate from the bundle subscription, and this field reports the leaf subscription’s [`originalTransactionId`](./originaltransactionid.md). The leaf subscription is the individual auto-renewable subscription your app contributes to the bundle. See [`willUnbundle`](./willunbundle.md).
- A migration moves a subscription to a new subscription in a different subscription group. For more information, see [Migrate a Subscription to Advanced Commerce API](../AdvancedCommerceAPI/migrate-subscription-to-advanced-commerce-api.md).

In every case, use this field to connect the customer’s new subscription to their existing record instead of treating them as a new subscriber. For the identifiers of a bundle itself, see [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md).

The App Store omits this field when there’s no previous subscription to link to.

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
- [type bundleTransactionId](./bundletransactionid.md)
  The unique identifier of the transaction for the bundle that includes this product.
- [type bundleOriginalTransactionId](./bundleoriginaltransactionid.md)
  The transaction identifier of the original purchase of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/previousoriginaltransactionid)*