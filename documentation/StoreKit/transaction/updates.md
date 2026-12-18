# updates

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

The asynchronous sequence that emits a transaction when the system creates or updates transactions that occur outside the app or on other devices.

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
static var updates: Transaction.Transactions { get }
```

## Mentions

- [Supporting offer codes in your app](../supporting-offer-codes-in-your-app.md)
- [Supporting win-back offers in your app](../supporting-win-back-offers-in-your-app.md)
- [Supporting subscription offer codes in your app](../supporting-subscription-offer-codes-in-your-app.md)
- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Testing an interrupted purchase in Xcode](../testing-an-interrupted-purchase-in-xcode.md)
- [Testing win-back offers in the sandbox environment](../testing-win-back-offers-in-the-sandbox-environment.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Testing a volume purchase in Xcode](../testing-a-volume-purchase-in-xcode.md)
- [Testing an offer code in Xcode](../testing-an-offer-code-in-xcode.md)
- [Testing Ask to Buy in the sandbox environment](../testing-ask-to-buy-in-the-sandbox-environment.md)
- [Testing purchases made outside your app](../testing-purchases-made-outside-your-app.md)
- [Getting started with Apple In-App Purchase using StoreKit views](../getting-started-with-in-app-purchases-using-storekit-views.md)
- [Managing the life cycle of multiseat subscriptions](../managing-the-life-cycle-of-multiseat-subscriptions.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Merchandising win-back offers in your app](../merchandising-win-back-offers-in-your-app.md)
- [Supporting monthly subscriptions with a 12-month commitment](../supporting-monthly-subscriptions-with-a-12-month-commitment.md)
- [Supporting multiseat purchases in your app](../supporting-multiseat-purchases-in-your-app.md)
- [Testing Apple In-App Purchases with StoreKit Testing in Xcode](../testing-in-app-purchases-with-storekit-testing-in-xcode.md)
- [Testing multiseat subscriptions](../testing-multiseat-subscriptions.md)

## Discussion

Use [`updates`](./updates.md) to receive new transactions while the app is running. This sequence receives transactions that occur outside of the app, such as Ask to Buy transactions, offer code redemptions, and purchases that customers make in the App Store. It also emits transactions that customers complete in your app on another device.

Note that after a successful Apple In-App Purchase on the same device, StoreKit returns the transaction through [`Product.PurchaseResult.success(_:)`](../product/purchaseresult/success%28_%29.md).

> ❗ **Important**:  Create a [`Task`](../../Swift/task.md) to iterate through the transactions from the listener as soon as your app launches. If your app has unfinished transactions, the [`updates`](./updates.md) listener receives them once, immediately after the app launches. Without the [`Task`](../../Swift/task.md) to listen for these transactions, your app may miss them.

The following example shows a class that creates a [`Task`](../../Swift/task.md) when it initializes. The task retrieves and processes any unfinished transactions.

```swift
final class TransactionObserver {
    
    var updates: Task<Void, Never>? = nil
    
    init() {
        updates = newTransactionListenerTask()
    }

    deinit {
        // Cancel the update handling task when you deinitialize the class.
        updates?.cancel()
    }
    
    private func newTransactionListenerTask() -> Task<Void, Never> {
        Task(priority: .background) {
            for await verificationResult in Transaction.updates {
                self.handle(updatedTransaction: verificationResult)
            }
        }
    }
    
    private func handle(updatedTransaction verificationResult: VerificationResult<Transaction>) {
        guard case .verified(let transaction) = verificationResult else {
            // Ignore unverified transactions.
            return
        }

        if let revocationDate = transaction.revocationDate {
            // Remove access to the product identified by transaction.productID.
            // Transaction.revocationReason provides details about
            // the revoked transaction.
            <#...#>
        } else if let expirationDate = transaction.expirationDate,
            expirationDate < Date() {
            // Do nothing, this subscription is expired.
            return
        } else if transaction.isUpgraded {
            // Do nothing, there is an active transaction
            // for a higher level of service.
            return
        } else {
            // Provide access to the product identified by
            // transaction.productID.
            <#...#>
        }
    }
    
}
```

The [`updates`](./updates.md) listener receives unfinished transactions just once at app launch, but you can use the [`unfinished`](./unfinished.md) listener to get your app’s unfinished transactions at any time. For information on finishing transactions, see [`finish()`](./finish%28%29.md).

## See Also

### Related Documentation
- [Supporting offer codes in your app](../supporting-offer-codes-in-your-app.md)
  Enable customers to redeem offer codes through the App Store or within your app.
- [Testing Ask to Buy in the sandbox environment](../testing-ask-to-buy-in-the-sandbox-environment.md)
  Verify that your app handles Ask to Buy purchases, including those made outside your app.
### Transaction history and entitlements
- [struct Transaction](../transaction.md)
  Information that represents the customer’s purchase of a product in your app.
- [static var all: Transaction.Transactions](./all.md)
  A sequence that emits all the customer’s transactions for your app.
- [static var currentEntitlements: Transaction.Transactions](./currententitlements.md)
  A sequence of the latest transactions that entitle a customer to Apple In-App Purchases and subscriptions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/updates)*