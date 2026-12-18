# subscriptionBundle(_:)

**Framework**: StoreKit  
**Kind**: method  
**Role**: Type Method

A merchandising kind that displays the subscription bundles in the bundle subscription group you specify.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.2+
- tvOS 26.0+

## Declaration

```swift
static func subscriptionBundle(_ groupID: String) -> AppStoreMerchandisingKind
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

Pass the value this method returns to [`presentMerchandising(_:from:)`](../appstore/presentmerchandising%28_,from%29-hkrd.md) or [`presentMerchandising(_:from:)`](../appstore/presentmerchandising%28_,from%29-8bblo.md) to present the bundle sheet.

> ❗ **Important**:  `groupID` is the bundle’s subscription group identifier, not its product identifier. A subscription bundle has a subscription group of its own, separate from the group that holds your app’s subscriptions, and the sheet merchandises the bundles in that group. Passing the bundle’s product identifier, which is the identifier you pass to [`products(for:)`](../product/products%28for%29.md), doesn’t merchandise the bundle.

For a customer who already subscribes through a bundle, pass the [`bundleSubscriptionGroupID`](../transaction/bundlesubscriptiongroupid.md) value on that customer’s transaction. [`bundleProductID`](../transaction/bundleproductid.md) is the bundle’s product identifier, and you don’t pass this value here. [`bundleSubscriptionGroupID`](../product/subscriptioninfo/renewalinfo/bundlesubscriptiongroupid.md) reports the same identifier for the next renewal period.

When the group you specify contains more than one bundle tier, the sheet merchandises those tiers together, and the App Store highlights the tier that’s most relevant to the customer’s current subscription state.

For more information on presenting the bundle sheet, see [Present the bundle sheet to merchandise bundles](../merchandising-bundles.md#Present-the-bundle-sheet-to-merchandise-bundles).

## Parameters

- `groupID`: The subscription group identifier of the subscription bundle to merchandise. This is the bundle’s subscription group identifier, not the bundle’s product identifier.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/appstoremerchandisingkind/subscriptionbundle(_:))*