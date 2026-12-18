# expirationReason

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The reason the auto-renewable subscription expired.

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
let expirationReason: Product.SubscriptionInfo.RenewalInfo.ExpirationReason?
```

## Mentions

- [Managing Price Increases for Auto-Renewable Subscriptions](../../../managing-price-increases-for-auto-renewable-subscriptions.md)
- [Testing billing retry and the billing grace period in Xcode](../../../testing-billing-retry-and-grace-periods-in-xcode.md)
- [Testing a subscription bundle or suite in Xcode](../../../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Testing price increase consent in Xcode](../../../testing-price-increase-consent-in-xcode.md)

## Discussion

This optional value is `nil` if the auto-renewable subscription is active and hasn’t expired.

## See Also

### Getting the renewal or expiration state
- [let state: Product.SubscriptionInfo.RenewalState](../status-swift.struct/state.md)
  The renewal state of the auto-renewable subscription.
- [let autoRenewPreference: String?](./autorenewpreference.md)
  The product ID of the auto-renewable subscription that will automatically renew.
- [let willAutoRenew: Bool](./willautorenew.md)
  A Boolean value that indicates whether the subscription automatically renews in the next period.
- [Product.SubscriptionInfo.RenewalInfo.ExpirationReason](./expirationreason-swift.struct.md)
  The reasons for auto-renewable subscription expirations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/expirationreason-swift.property)*