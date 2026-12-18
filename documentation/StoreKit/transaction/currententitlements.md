# currentEntitlements

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

A sequence of the latest transactions that entitle a customer to Apple In-App Purchases and subscriptions.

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
static var currentEntitlements: Transaction.Transactions { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Testing a volume purchase in Xcode](../testing-a-volume-purchase-in-xcode.md)
- [Testing billing retry and the billing grace period in Xcode](../testing-billing-retry-and-grace-periods-in-xcode.md)
- [Testing restoring purchases in Xcode](../testing-restoring-purchases-in-xcode.md)
- [Supporting offer codes in your app](../supporting-offer-codes-in-your-app.md)
- [Supporting subscription offer codes in your app](../supporting-subscription-offer-codes-in-your-app.md)
- [Supporting win-back offers in your app](../supporting-win-back-offers-in-your-app.md)
- [Getting started with Apple In-App Purchase using StoreKit views](../getting-started-with-in-app-purchases-using-storekit-views.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Supporting business model changes by using the app transaction](../supporting-business-model-changes-by-using-the-app-transaction.md)
- [Supporting monthly subscriptions with a 12-month commitment](../supporting-monthly-subscriptions-with-a-12-month-commitment.md)
- [Supporting multiseat purchases in your app](../supporting-multiseat-purchases-in-your-app.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Testing multiseat subscriptions](../testing-multiseat-subscriptions.md)

## Discussion

The current entitlements sequence emits the latest transaction for each product the customer has an entitlement to, specifically:

- A transaction for each non-consumable Apple In-App Purchase
- The latest transaction for each auto-renewable subscription that has a [`Product.SubscriptionInfo.RenewalState`](../product/subscriptioninfo/renewalstate.md) state of [`subscribed`](../product/subscriptioninfo/renewalstate/subscribed.md) or [`inGracePeriod`](../product/subscriptioninfo/renewalstate/ingraceperiod.md)
- The latest transaction for each non-renewing subscription, including finished ones
- The latest transaction for a subscription the customer gets through a subscription bundle or a subscription suite, on the same terms as any other auto-renewable subscription

Bundles and suites need no special handling here. The transaction that the sequence emits describes your app’s subscription, so the entitlement logic your app already uses works unchanged; read [`bundleProductID`](./bundleproductid.md) on the transaction when you need to know that a bundle or suite is the source of the entitlement. Because the sequence emits transactions, a single pass both entitles the customer and tells you where the entitlement came from. For more information on determining entitlements for a bundle or a suite, see [Determine entitlements and subscription status](../merchandising-bundles.md#Determine-entitlements-and-subscription-status) and [Determine entitlements and subscription status](../merchandising-suites.md#Determine-entitlements-and-subscription-status).

Products that the App Store has refunded or revoked don’t appear in the current entitlements. Consumable Apple In-App Purchases also don’t appear in the current entitlements. To get transactions for unfinished consumables, use the [`unfinished`](./unfinished.md) or [`all`](./all.md) sequences in [`Transaction`](../transaction.md).

The following example illustrates iterating through the current entitlements:

```swift
func refreshPurchasedProducts() async {
    // Iterate through the user's purchased products.
    for await verificationResult in Transaction.currentEntitlements {
        switch verificationResult {
        case .verified(let transaction):
            // Check the type of product for the transaction
            // and provide access to the content as appropriate.
            ...
        case .unverified(let unverifiedTransaction, let verificationError):
            // Handle unverified transactions based on your
            // business model.
            ...
        }
    }
}
```

## See Also

### Transaction history and entitlements
- [struct Transaction](../transaction.md)
  Information that represents the customer’s purchase of a product in your app.
- [static var updates: Transaction.Transactions](./updates.md)
  The asynchronous sequence that emits a transaction when the system creates or updates transactions that occur outside the app or on other devices.
- [static var all: Transaction.Transactions](./all.md)
  A sequence that emits all the customer’s transactions for your app.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/currententitlements)*