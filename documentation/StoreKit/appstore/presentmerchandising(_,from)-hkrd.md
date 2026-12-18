# presentMerchandising(_:from:)

**Framework**: StoreKit  
**Kind**: method  
**Role**: Type Method

Displays a sheet that merchandises your subscription bundles, using the specified view controller.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- tvOS 26.0+

## Declaration

```swift
@MainActor
static func presentMerchandising(_ kind: AppStoreMerchandisingKind, from controller: UIViewController) async throws -> AppStoreMerchandisingKind.PresentationResult
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Return Value

An [`AppStoreMerchandisingKind.PresentationResult`](../appstoremerchandisingkind/presentationresult.md) that describes how the customer finished with the sheet.

## Discussion

> **Throws**: A [`StoreKitError`](../storekiterror.md) if the App Store can’t present the sheet.

## Discussion

The sheet is full-screen, and the App Store completes the purchase in it, so your app doesn’t call [`purchase(options:)`](../product/purchase%28options%29.md) for a bundle that a customer buys this way. Pass [`subscriptionBundle(_:)`](../appstoremerchandisingkind/subscriptionbundle%28_%29.md) with the bundle’s subscription group identifier — not its product identifier — to choose what the sheet merchandises. For a customer who already subscribes through a bundle, [`bundleSubscriptionGroupID`](../transaction/bundlesubscriptiongroupid.md) is that identifier.

The App Store personalizes which bundle the sheet highlights, using the customer’s current subscription state. Personalization applies only when you offer multiple bundle tiers; when you offer a single tier, the sheet merchandises that bundle to every customer.

Call this method on the main actor. It suspends until the customer finishes with the sheet, and then returns an [`AppStoreMerchandisingKind.PresentationResult`](../appstoremerchandisingkind/presentationresult.md): [`AppStoreMerchandisingKind.PresentationResult.purchaseCompleted(_:)`](../appstoremerchandisingkind/presentationresult/purchasecompleted%28_%29.md) carries a [`Product.PurchaseResult`](../product/purchaseresult.md) that you handle exactly as you handle the result of [`purchase(options:)`](../product/purchase%28options%29.md), and [`AppStoreMerchandisingKind.PresentationResult.dismissed`](../appstoremerchandisingkind/presentationresult/dismissed.md) means the customer closed the sheet without purchasing. Because the result type isn’t frozen from your app’s perspective, include an `@unknown default` case when you switch over the result. When the App Store can’t present the sheet, this method throws a [`StoreKitError`](../storekiterror.md) instead of returning a result.

The sheet merchandises subscription bundles only. It doesn’t merchandise subscription suites, individual auto-renewable subscriptions, or any other kind of in-app purchase.

> ❗ **Important**:  The bundle sheet ships before the rest of the bundle API, and the parts have different requirements. For the two availability tiers and how to gate your code, see [Present the bundle sheet to merchandise bundles](../merchandising-bundles.md#Present-the-bundle-sheet-to-merchandise-bundles).

In macOS, use [`presentMerchandising(_:from:)`](./presentmerchandising%28_,from%29-8bblo.md) instead.

For more information on presenting the bundle sheet, see [Present the bundle sheet to merchandise bundles](../merchandising-bundles.md#Present-the-bundle-sheet-to-merchandise-bundles).

## Parameters

- `kind`: The kind of merchandising the sheet displays. Pass [`subscriptionBundle(_:)`](../appstoremerchandisingkind/subscriptionbundle%28_%29.md) with the subscription group identifier of the bundle you want to merchandise.
- `controller`: The [`UIViewController`](../../UIKit/uiviewcontroller.md) on which the system displays the sheet.

## See Also

### Merchandising
- [static func presentMerchandising(AppStoreMerchandisingKind, from: NSWindow) async throws -> AppStoreMerchandisingKind.PresentationResult](./presentmerchandising%28_,from%29-8bblo.md)
  Displays a sheet that merchandises your subscription bundles, using the specified window.
- [struct AppStoreMerchandisingKind](../appstoremerchandisingkind.md)
  A type that specifies which subscription offerings the App Store displays in a merchandising sheet.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/appstore/presentmerchandising(_:from:)-hkrd)*