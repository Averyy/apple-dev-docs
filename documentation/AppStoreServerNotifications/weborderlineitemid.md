# webOrderLineItemId

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The unique identifier of subscription purchase events across devices, including subscription renewals.

**Availability**:
- App Store Server Notifications 2.0+

## Declaration

```
string webOrderLineItemId
```

## Discussion

This value applies only to auto-renewable subscriptions.

## See Also

### Transaction identifiers
- [type originalTransactionId](./originaltransactionid.md)
  The original transaction identifier of a purchase.
- [type transactionId](./transactionid.md)
  The unique identifier for a transaction, such as an In-App Purchase, restored purchase, or subscription renewal.
- [type previousOriginalTransactionId](./previousoriginaltransactionid.md)
  The original transaction identifier of the subscription that this subscription replaces.
- [type bundleTransactionId](./bundletransactionid.md)
  The unique identifier of the transaction for the bundle that includes this product.
- [type bundleOriginalTransactionId](./bundleoriginaltransactionid.md)
  The transaction identifier of the original purchase of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/weborderlineitemid)*