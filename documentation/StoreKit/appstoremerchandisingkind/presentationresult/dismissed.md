# AppStoreMerchandisingKind.PresentationResult.dismissed

**Framework**: StoreKit  
**Kind**: case  
**Role**: Case

The customer closed the sheet without purchasing a subscription bundle.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.2+
- tvOS 26.0+

## Declaration

```swift
case dismissed
```

## Mentions

- [Merchandising subscription bundles in your app](../../merchandising-bundles.md)

## Discussion

This result isn’t an error, and it needs no recovery. The customer either decided not to purchase a bundle, or dismissed the sheet before deciding. Leave the customer’s entitlements as they are, and continue where they left off in your app.

A dismissal doesn’t indicate whether the customer already subscribes. To determine that, check [`currentEntitlements`](../../transaction/currententitlements.md) or [`status`](../../product/subscriptioninfo/status-swift.property.md), as you do at any other point in your app.

For more information on presenting the bundle sheet, see [Present the bundle sheet to merchandise bundles](../../merchandising-bundles.md#Present-the-bundle-sheet-to-merchandise-bundles).

## See Also

### Enumeration cases
- [AppStoreMerchandisingKind.PresentationResult.purchaseCompleted(_:)](./purchasecompleted%28_%29.md)
  The customer completed the purchase flow in the sheet, and the associated value carries its outcome.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/appstoremerchandisingkind/presentationresult/dismissed)*