# purchase(options:)

**Framework**: StoreKit  
**Kind**: method  
**Role**: Instance Method

Initiates a purchase for the product with the App Store and displays the confirmation sheet.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 15.0+
- watchOS 8.0+

## Declaration

```swift
@MainActor
func purchase(options: Set<Product.PurchaseOption> = []) async throws -> Product.PurchaseResult
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Testing Ask to Buy in the sandbox environment](../testing-ask-to-buy-in-the-sandbox-environment.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Supporting promoted Apple In-App Purchases in your app](../supporting-promoted-in-app-purchases-in-your-app.md)
- [Testing an interrupted purchase in Xcode](../testing-an-interrupted-purchase-in-xcode.md)
- [Testing Apple In-App Purchases with StoreKit Testing in Xcode](../testing-in-app-purchases-with-storekit-testing-in-xcode.md)
- [Managing the life cycle of multiseat subscriptions](../managing-the-life-cycle-of-multiseat-subscriptions.md)
- [Merchandising win-back offers in your app](../merchandising-win-back-offers-in-your-app.md)
- [Sending Advanced Commerce API requests from your app](../sending-advanced-commerce-api-requests-from-your-app.md)
- [Supporting multiseat purchases in your app](../supporting-multiseat-purchases-in-your-app.md)
- [Supporting win-back offers in your app](../supporting-win-back-offers-in-your-app.md)
- [Testing a promotional offer in Xcode](../testing-a-promotional-offer-in-xcode.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Return Value

Returns a [`Product.PurchaseResult`](./purchaseresult.md).

## Discussion

StoreKit provides several APIs you can use to enable customers to initiate a purchase. Before using [`purchase(options:)`](./purchase%28options%29.md) consider the following APIs and choose the one that best suits your app’s implementation:

- Use [`PurchaseAction`](../purchaseaction.md) for apps that use [SwiftUI](../../SwiftUI/SwiftUI.md) on any platform, including multi-scene apps for visionOS.
- Use [`purchase(confirmIn:options:)`](./purchase%28confirmin,options%29-6dj6y.md) for apps that use [UIKit](../../UIKit/UIKit.md).
- Use [`purchase(confirmIn:options:)`](./purchase%28confirmin,options%29-8eai6.md) for apps that run on macOS and use [AppKit](../../AppKit/AppKit.md).
- Use [`purchase(options:)`](./purchase%28options%29.md) for apps that runs on watchOS.

> ❗ **Important**:  If you use StoreKit views such as [`ProductView`](../productview.md), [`StoreView`](../storeview.md), or [`SubscriptionStoreView`](../subscriptionstoreview.md) you don’t need to call any other API to initiate a purchase. StoreKit manages the purchase action automatically, including presenting the purchase confirmation UI. For more information, see [StoreKit views](../storekit-views.md).

### Use the purchase API

Call the [`purchase(options:)`](./purchase%28options%29.md) method when a customer initiates a purchase, either within your app or after selecting a promoted Apple In-App Purchase on the App Store. This method brings up the system-confirmation sheet. The user can confirm to complete the transaction or cancel it.

Include the purchase options to provide additional information about the purchase, such as:

- [`appAccountToken(_:)`](./purchaseoption/appaccounttoken%28_%29.md) to associate the purchase with the resulting transaction
- [`promotionalOffer(offerID:keyID:nonce:signature:timestamp:)`](./purchaseoption/promotionaloffer%28offerid,keyid,nonce,signature,timestamp%29.md), if the customer is redeeming a promotional offer for an auto-renewable subscription
- [`quantity(_:)`](./purchaseoption/quantity%28_%29.md), if the customer is purchasing more than one of the product

The following example illustrates calling [`purchase(options:)`](./purchase%28options%29.md) using the `options` parameter to provide an app account token:

```swift
let appAccountToken = <# Generate an app account token. #>
let purchaseResult = try await product.purchase(options: [
    .appAccountToken(appAccountToken)
])
```

If you’re testing your app in the sandbox environment, test an Ask to Buy scenario by turning on Ask to Buy for your Sandbox Apple Account, or by setting the [`simulatesAskToBuyInSandbox(_:)`](./purchaseoption/simulatesasktobuyinsandbox%28_%29.md) purchase option to `true`. For information about testing Ask to Buy in the sandbox, see [Testing Ask to Buy in the sandbox environment](../testing-ask-to-buy-in-the-sandbox-environment.md). For more information about Ask to Buy, see [Approve what kids buy with Ask to Buy](https://support.apple.com/en-us/HT201089).

This method may throw a [`Product.PurchaseError`](./purchaseerror.md) or [`StoreKitError`](../storekiterror.md).

For more information about purchases that users initiate on the App Store, see [Promoting Apple In-App Purchases](../promoting-in-app-purchases.md).

## Parameters

- `options`: A set of options you can associate with the purchase.

## See Also

### Purchase requests and results
- [struct PurchaseAction](../purchaseaction.md)
  An action that starts an Apple In-App Purchase.
- [Product.PurchaseResult](./purchaseresult.md)
  The result of a purchase.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/purchase(options:))*