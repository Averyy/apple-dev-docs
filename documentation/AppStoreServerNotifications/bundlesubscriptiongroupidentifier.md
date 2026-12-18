# bundleSubscriptionGroupIdentifier

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The subscription group identifier of the bundle that includes this product.

**Availability**:
- App Store Server Notifications 2.26+

## Declaration

```
string bundleSubscriptionGroupIdentifier
```

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

Your app keeps its auto-renewable subscriptions in its own subscription group, and a subscription bundle has a subscription group of its own. [`subscriptionGroupIdentifier`](./subscriptiongroupidentifier.md) is the group of your product’s subscription, which is what the notification describes, and this field is the group of the bundle that includes that subscription.

A subscription suite also has a subscription group of its own, which Apple configures, and each participating app keeps its service-only products in the app’s own group. For a product in a suite, this field is the identifier of the suite’s subscription group.

This field is omitted when the customer purchases the product on its own, outside a bundle.

> ❗ **Important**:  Determine entitlement and subscription status from your own subscription group, not from the group of the bundle or the suite. Read this field only to identify the bundle or the suite.

## See Also

### Bundles and suites
- [type bundleProductId](./bundleproductid.md)
  The product identifier of the bundle that includes this product.
- [type willUnbundle](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/bundlesubscriptiongroupidentifier)*