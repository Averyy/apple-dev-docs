# unbundled

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

The subscription expired because the customer left the subscription bundle.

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
@backDeployed(before: iOS 27.0, macOS 27.0, tvOS 27.0, watchOS 27.0, visionOS 27.0)
static var unbundled: Product.SubscriptionInfo.RenewalInfo.ExpirationReason { get }
```

## Mentions

- [Testing a subscription bundle or suite in Xcode](../../../../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

The App Store sets this expiration reason when a subscription bundle expires because the customer chose to leave it. Your app’s subscription renews as a standalone product from that date, at its standalone price, so the customer keeps access to your content.

To see the change coming before the expiration, check [`willUnbundle`](../willunbundle.md), which is `true` while the subscription is set to leave the bundle at the next renewal and renew on its own.

> **Note**:  This expiration reason differs from [`autoRenewDisabled`](./autorenewdisabled.md), which indicates the customer canceled and the subscription doesn’t renew.

On your server, the equivalent signal is an `expirationIntent` of `6` on the expired bundle. For more information about unbundling, see [Merchandising subscription bundles in your app](../../../../merchandising-bundles.md).

## See Also

### Getting the expiration reason
- [static let autoRenewDisabled: Product.SubscriptionInfo.RenewalInfo.ExpirationReason](./autorenewdisabled.md)
  The auto-renewable subscription expired because the customer voluntarily canceled their subscription.
- [static let billingError: Product.SubscriptionInfo.RenewalInfo.ExpirationReason](./billingerror.md)
  The auto-renewable subscription expired because of a billing error.
- [static let didNotConsentToPriceIncrease: Product.SubscriptionInfo.RenewalInfo.ExpirationReason](./didnotconsenttopriceincrease.md)
  The subscription expired because the customer didn’t consent to a price increase that requires customer consent.
- [static let productUnavailable: Product.SubscriptionInfo.RenewalInfo.ExpirationReason](./productunavailable.md)
  The auto-renewable subscription expired because the product was unavailable for purchase at the time of the renewal.
- [static let unknown: Product.SubscriptionInfo.RenewalInfo.ExpirationReason](./unknown.md)
  The auto-renewable subscription expired for an unknown reason.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/expirationreason-swift.struct/unbundled)*