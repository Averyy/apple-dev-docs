# AppStoreMerchandisingKind.PresentationResult

**Framework**: StoreKit  
**Kind**: enum  
**Role**: Enumeration

The outcome of presenting the App Store merchandising sheet.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.2+
- tvOS 26.0+

## Declaration

```swift
enum PresentationResult
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)

## Discussion

[`presentMerchandising(_:from:)`](../appstore/presentmerchandising%28_,from%29-hkrd.md) and [`presentMerchandising(_:from:)`](../appstore/presentmerchandising%28_,from%29-8bblo.md) return a value of this type when the customer finishes with the sheet. [`AppStoreMerchandisingKind.PresentationResult.dismissed`](./presentationresult/dismissed.md) means the customer closed the sheet without purchasing.

The sheet completes the purchase itself, so [`AppStoreMerchandisingKind.PresentationResult.purchaseCompleted(_:)`](./presentationresult/purchasecompleted%28_%29.md) carries a [`Product.PurchaseResult`](../product/purchaseresult.md) that you handle exactly as you handle the result of [`purchase(options:)`](../product/purchase%28options%29.md): verify the transaction, deliver your content, and call [`finish()`](../transaction/finish%28%29.md). Your app doesn’t call [`purchase(options:)`](../product/purchase%28options%29.md) for a bundle that a customer buys in the sheet.

From your app’s perspective this type isn’t frozen, so a later release can add results. Include an `@unknown default` case in any switch statement over a presentation result.

For more information on presenting the bundle sheet, see [Present the bundle sheet to merchandise bundles](../merchandising-bundles.md#Present-the-bundle-sheet-to-merchandise-bundles).

## Topics

### Enumeration cases
- [AppStoreMerchandisingKind.PresentationResult.dismissed](./presentationresult/dismissed.md)
  The customer closed the sheet without purchasing a subscription bundle.
- [AppStoreMerchandisingKind.PresentationResult.purchaseCompleted(_:)](./presentationresult/purchasecompleted%28_%29.md)
  The customer completed the purchase flow in the sheet, and the associated value carries its outcome.

## Relationships

### Conforms To
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/appstoremerchandisingkind/presentationresult)*