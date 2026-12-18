# bundleSubscriptionGroupIdentifier

**Framework**: App Store Server API  
**Kind**: typealias  
**Role**: Type

The subscription group identifier of the bundle that includes this product.

**Availability**:
- App Store Server API 1.26+

## Declaration

```
string bundleSubscriptionGroupIdentifier
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Discussion

A subscription bundle is a product in its own right, identified by [`bundleProductId`](./bundleproductid.md), and it has a subscription group of its own that [`bundleSubscriptionGroupIdentifier`](./bundlesubscriptiongroupidentifier.md) reports. The leaf subscriptions, the individual auto-renewable subscriptions your app contributes to the bundle, belong to their own subscription groups, which [`subscriptionGroupIdentifier`](./subscriptiongroupidentifier.md) reports.

This field is omitted when the customer purchases the product on its own, outside a bundle.

> ❗ **Important**:  Determine entitlement and subscription status from [`productId`](./productid.md). Read this field only to identify the bundle’s subscription group.

## See Also

### Bundles and suites
- [type bundleProductId](./bundleproductid.md)
  The product identifier of the bundle that includes this product.
- [type willUnbundle](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/bundlesubscriptiongroupidentifier)*