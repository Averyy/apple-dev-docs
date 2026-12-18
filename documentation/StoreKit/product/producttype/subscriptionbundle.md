# subscriptionBundle

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

A single product that groups auto-renewable subscriptions from one or more apps.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
static let subscriptionBundle: Product.ProductType
```

## Mentions

- [Merchandising subscription bundles in your app](../../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Merchandising subscription suites in your app](../../merchandising-suites.md)

## Discussion

A product of this type, which is a subscription bundle, has its own product identifier, its own subscription group, and its own price; a customer can purchase it from any of the participating apps. Apple configures subscription bundles, including the subscriptions a bundle contains and the bundle’s price; bundles aren’t visible or configurable in App Store Connect.

[`subscription`](../subscription.md) isn’t `nil` for a bundle product, so you read the bundle’s duration from [`subscriptionPeriod`](../subscriptioninfo/subscriptionperiod.md) and its subscription group from [`subscriptionGroupID`](../subscriptioninfo/subscriptiongroupid.md), the same way you do for an auto-renewable subscription. [`bundledSubscriptions`](../subscriptioninfo/bundledsubscriptions.md) lists the subscriptions the bundle contains, each as a [`Product.SubscriptionInfo.BundledSubscription`](../subscriptioninfo/bundledsubscription.md).

Purchasing a bundle creates a transaction for the subscription that your app contributes to the bundle, not for the bundle product itself. [`productID`](../../transaction/productid.md) is your app’s subscription, and [`bundleProductID`](../../transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](../../transaction/bundlesubscriptiongroupid.md) identify the bundle the customer purchased.

For more information about bundles, see [Merchandising subscription bundles in your app](../../merchandising-bundles.md).

## See Also

### Getting the Product Type
- [static let consumable: Product.ProductType](./consumable.md)
  A consumable Apple In-App Purchase.
- [static let nonConsumable: Product.ProductType](./nonconsumable.md)
  A non-consumable Apple In-App Purchase.
- [static let nonRenewable: Product.ProductType](./nonrenewable.md)
  A non-renewing subscription.
- [static let autoRenewable: Product.ProductType](./autorenewable.md)
  An auto-renewable subscription.
- [static let subscriptionSuite: Product.ProductType](./subscriptionsuite.md)
  A subscription that a customer can use across several of your apps.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/producttype/subscriptionbundle)*