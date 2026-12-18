# transactionId

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The unique identifier for a transaction, such as an In-App Purchase, restored purchase, or subscription renewal.

**Availability**:
- App Store Server Notifications 2.0+

## Declaration

```
string transactionId
```

## Discussion

The App Store generates a new value for transaction identifier every time the subscription automatically renews or the user restores it on a new device.

When a user first purchases a subscription, the transaction identifier always matches the original transaction identifier ([`originalTransactionId`](./originaltransactionid.md)). For a restore or renewal, the transaction identifier doesn’t match the original transaction identifier. If a user restores or renews the same subscription multiple times, each restore or renewal has a unique transaction identifier.

## See Also

### Transaction identifiers
- [type originalTransactionId](./originaltransactionid.md)
  The original transaction identifier of a purchase.
- [type webOrderLineItemId](./weborderlineitemid.md)
  The unique identifier of subscription purchase events across devices, including subscription renewals.
- [type previousOriginalTransactionId](./previousoriginaltransactionid.md)
  The original transaction identifier of the subscription that this subscription replaces.
- [type bundleTransactionId](./bundletransactionid.md)
  The unique identifier of the transaction for the bundle that includes this product.
- [type bundleOriginalTransactionId](./bundleoriginaltransactionid.md)
  The transaction identifier of the original purchase of the bundle that includes this product.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/transactionid)*