# latestTransaction

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The most recent transaction for the product.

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
var latestTransaction: VerificationResult<Transaction>? { get async }
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)

## Discussion

This value is `nil` if the customer has never purchased this product. The following code example illustrates requesting the most recent transaction for a product to determine whether the customer has purchased the product:

```swift
guard let resultingTransaction = await product.latestTransaction else {
    // The customer hasn't purchased this product.
    return
}
guard case .verified(let transaction) = resultingTransaction else {
    // Ignore unverified transactions.
    return
}
// Update your app based on the details from the most recent transaction.
```

By default, when the [`SKIncludeConsumableInAppPurchaseHistory`](../../BundleResources/information-property-list/skincludeconsumableinapppurchasehistory.md) property list key is `false`, this value excludes finished consumable Apple In-App Purchases unless they are refunded or revoked.

If you set the [`SKIncludeConsumableInAppPurchaseHistory`](../../BundleResources/information-property-list/skincludeconsumableinapppurchasehistory.md) property list key to `true`, this value returns all transactions, including consumable Apple In-App Purchases that your app marked as finished ([`finish()`](../transaction/finish%28%29.md)).


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/latesttransaction)*