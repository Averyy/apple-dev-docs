# finish()

**Framework**: StoreKit  
**Kind**: method  
**Role**: Instance Method

Indicates to the App Store that the app delivered the purchased content or enabled the service to finish the transaction.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 15.0+
- visionOS 1.0+
- watchOS 8.0+

## Declaration

```swift
func finish() async
```

## Mentions

- [Supporting offer codes in your app](../supporting-offer-codes-in-your-app.md)
- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Supporting subscription offer codes in your app](../supporting-subscription-offer-codes-in-your-app.md)
- [Supporting win-back offers in your app](../supporting-win-back-offers-in-your-app.md)
- [Testing a volume purchase in Xcode](../testing-a-volume-purchase-in-xcode.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Supporting promoted Apple In-App Purchases in your app](../supporting-promoted-in-app-purchases-in-your-app.md)
- [Testing a promotional offer in Xcode](../testing-a-promotional-offer-in-xcode.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Testing an interrupted purchase in Xcode](../testing-an-interrupted-purchase-in-xcode.md)
- [Testing an introductory offer in Xcode](../testing-an-introductory-offer-in-xcode.md)
- [Testing an offer code in Xcode](../testing-an-offer-code-in-xcode.md)
- [Testing Ask to Buy in the sandbox environment](../testing-ask-to-buy-in-the-sandbox-environment.md)
- [Testing at all stages of development with Xcode and the sandbox](../testing-at-all-stages-of-development-with-xcode-and-the-sandbox.md)
- [Testing Apple In-App Purchases with StoreKit Testing in Xcode](../testing-in-app-purchases-with-storekit-testing-in-xcode.md)

## Discussion

Call [`finish()`](./finish%28%29.md) to complete a transaction after you deliver the purchased content or enable the purchased service. For on-demand resources, don’t finish the transaction until the app completes downloading the resource or you’ve otherwise delivered the resource.

### Finish a bundle or suite transaction only after you deliver the service

For a subscription the customer gets through a subscription bundle or a subscription suite, finishing the transaction is the signal that your app has entitled the customer to the service. Finish it only after you link the subscription to the customer’s account in your service and they can actually use it.

Finishing after you link the subscription matters more in bundles and suites than it does for a standalone subscription. A bundle groups subscriptions from one or more of your apps, so a customer who purchases a bundle may not open every app it covers. An unfinished transaction tells the App Store that the customer isn’t set up yet, and it’s what can prompt them to access the remaining subscriptions in their bundle. Finishing before you link the subscription suppresses that prompt while the customer still has no access, and leaving a transaction unfinished after you’ve delivered the service can prompt them for something they already have.

Use the server-to-server [`Finish Transaction`](../../AppStoreServerAPI/finish-transaction.md) endpoint when your service completes the entitlement on your server rather than in your app.

For more information about bundles and suites, see [Merchandising subscription bundles in your app](../merchandising-bundles.md) and [Merchandising subscription suites in your app](../merchandising-suites.md).

## See Also

### Finishing the transaction
- [static var unfinished: Transaction.Transactions](./unfinished.md)
  A sequence that emits unfinished transactions for the customer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/finish())*