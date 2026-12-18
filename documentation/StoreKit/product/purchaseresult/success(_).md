# Product.PurchaseResult.success(_:)

**Framework**: StoreKit  
**Kind**: case  
**Role**: Case

The purchase succeeded and results in a transaction.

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
case success(VerificationResult<Transaction>)
```

## Mentions

- [Testing a promotional offer in Xcode](../../testing-a-promotional-offer-in-xcode.md)
- [Testing Ask to Buy in Xcode](../../testing-ask-to-buy-in-xcode.md)
- [Testing Apple In-App Purchases with StoreKit Testing in Xcode](../../testing-in-app-purchases-with-storekit-testing-in-xcode.md)

## See Also

### Getting the Purchase Results
- [Product.PurchaseResult.userCancelled](./usercancelled.md)
  The user canceled the purchase.
- [Product.PurchaseResult.pending](./pending.md)
  The purchase is pending, and requires action from the customer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/purchaseresult/success(_:))*