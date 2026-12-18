# subscriptionSuite

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

A subscription that a customer can use across several of your apps.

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
static let subscriptionSuite: Product.ProductType
```

## Mentions

- [Merchandising subscription suites in your app](../../merchandising-suites.md)
- [Testing a subscription bundle or suite in Xcode](../../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Merchandising subscription bundles in your app](../../merchandising-bundles.md)

## Discussion

A product of this type — a subscription suite — offers one subscription in more than one of your apps. A suite differs from a subscription bundle: a bundle is a single purchasable product that groups two or more different auto-renewable subscriptions, each of which a customer could also buy on its own, whereas a suite delivers a single service across your own apps and is the only purchasable product in the arrangement. The subscriptions a suite entitles a customer to exist to deliver that service; you don’t merchandise them and a customer can’t purchase them individually. So there’s no upgrading into a suite from an individual subscription, and no leaving a suite while keeping one — [`willUnbundle`](../subscriptioninfo/renewalinfo/willunbundle.md) doesn’t apply. The mechanics of a suite — how you configure one, and how each of your apps entitles a customer who subscribes to it — are described in [Merchandising subscription suites in your app](../../merchandising-suites.md).

> **Note**:  This product type is the only symbol in StoreKit that names suites. There’s no `suiteProductID`, and no suite equivalent of [`subscriptionBundle(_:)`](../../appstoremerchandisingkind/subscriptionbundle%28_%29.md). When you adopt a subscription suite, you work with the bundle-named API — [`bundleProductID`](../../transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](../../transaction/bundlesubscriptiongroupid.md) — the same properties a subscription bundle uses. [`bundledSubscriptions`](../subscriptioninfo/bundledsubscriptions.md) isn’t one of them: that array is populated only when [`type`](../type.md) is [`subscriptionBundle`](./subscriptionbundle.md), and is empty for a suite.

[`AppStoreMerchandisingKind`](../../appstoremerchandisingkind.md) offers only [`subscriptionBundle(_:)`](../../appstoremerchandisingkind/subscriptionbundle%28_%29.md), so the bundle sheet merchandises subscription bundles only. Merchandise a suite in your own UI, using the metadata on [`Product`](../../product.md).

For more information about the bundle-named API that both product types use, see [Merchandising subscription bundles in your app](../../merchandising-bundles.md).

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
- [static let subscriptionBundle: Product.ProductType](./subscriptionbundle.md)
  A single product that groups auto-renewable subscriptions from one or more apps.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/producttype/subscriptionsuite)*