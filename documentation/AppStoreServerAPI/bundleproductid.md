# bundleProductId

**Framework**: App Store Server API  
**Kind**: typealias  
**Role**: Type

The product identifier of the bundle that includes this product.

**Availability**:
- App Store Server API 1.26+

## Declaration

```
string bundleProductId
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Discussion

A subscription bundle purchase creates a transaction for each subscription the bundle includes — its *leaf subscriptions* — and not for the bundle product itself. A leaf subscription is the individual auto-renewable subscription your app contributes to the bundle; it’s the same product the customer can also buy on its own. [`productId`](./productid.md) is your leaf subscription’s identifier, and [`bundleProductId`](./bundleproductid.md) is the product identifier of the bundle that includes it.

This field is omitted when the customer purchases the product on its own, outside a bundle.

Compare the value in [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md) with the value in [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md) to detect a pending change of bundle tier. A customer’s move to a higher tier takes effect immediately, so both payloads report the new bundle. A move to a lower tier takes effect at the next renewal date, and while that change is pending, the transaction reports the bundle the customer has now and the renewal information reports the bundle the subscription renews into.

> **Note**:  Read this field, `bundleProductId`, when your server needs to know that a bundle is the source of a customer’s entitlement to a resource. But entitle the customer with [`productId`](./productid.md), which is the same whether the customer purchases the product on its own or as part of a bundle.

## See Also

### Bundles and suites
- [type bundleSubscriptionGroupIdentifier](./bundlesubscriptiongroupidentifier.md)
  The subscription group identifier of the bundle that includes this product.
- [type willUnbundle](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/bundleproductid)*