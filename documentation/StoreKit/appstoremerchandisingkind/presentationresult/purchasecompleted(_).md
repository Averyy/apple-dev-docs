# AppStoreMerchandisingKind.PresentationResult.purchaseCompleted(_:)

**Framework**: StoreKit  
**Kind**: case  
**Role**: Case

The customer completed the purchase flow in the sheet, and the associated value carries its outcome.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.2+
- tvOS 26.0+

## Declaration

```swift
case purchaseCompleted(Product.PurchaseResult)
```

## Mentions

- [Merchandising subscription bundles in your app](../../merchandising-bundles.md)

## Discussion

The sheet completes the purchase itself, so the associated [`Product.PurchaseResult`](../../product/purchaseresult.md) is the same value your app receives from [`purchase(options:)`](../../product/purchase%28options%29.md), and you handle it the same way.

> ❗ **Important**:  This result doesn’t mean the purchase succeeded. The associated [`Product.PurchaseResult`](../../product/purchaseresult.md) is [`Product.PurchaseResult.success(_:)`](../../product/purchaseresult/success%28_%29.md) only when the App Store completed the purchase. It’s [`Product.PurchaseResult.pending`](../../product/purchaseresult/pending.md) when the purchase needs an action from the customer, such as Ask to Buy approval, before it completes, and [`Product.PurchaseResult.userCancelled`](../../product/purchaseresult/usercancelled.md) when the customer canceled. Switch over the associated value before you entitle the customer.

For a successful purchase, the [`VerificationResult`](../../verificationresult.md) in [`Product.PurchaseResult.success(_:)`](../../product/purchaseresult/success%28_%29.md) contains a transaction for your app’s subscription, which is the subscription your app contributes to the bundle, not for the bundle product. Verify it with [`payloadValue`](../../verificationresult/payloadvalue.md), deliver your content using [`productID`](../../transaction/productid.md), and call [`finish()`](../../transaction/finish%28%29.md). [`bundleProductID`](../../transaction/bundleproductid.md) and [`bundleSubscriptionGroupID`](../../transaction/bundlesubscriptiongroupid.md) on that transaction identify the bundle that the customer purchased.

For more information on purchasing a bundle, see [Purchase a bundle](../../merchandising-bundles.md#Purchase-a-bundle).

## See Also

### Enumeration cases
- [AppStoreMerchandisingKind.PresentationResult.dismissed](./dismissed.md)
  The customer closed the sheet without purchasing a subscription bundle.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/appstoremerchandisingkind/presentationresult/purchasecompleted(_:))*