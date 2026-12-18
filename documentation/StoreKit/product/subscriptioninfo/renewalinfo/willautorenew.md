# willAutoRenew

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

A Boolean value that indicates whether the subscription automatically renews in the next period.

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
let willAutoRenew: Bool
```

## Mentions

- [Managing the life cycle of monthly subscriptions with a 12-month commitment](../../../managing-lifecycle-of-monthly-subscriptions-with-a-12-month-commitment.md)
- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../../../merchandising-suites.md)
- [Supporting win-back offers in your app](../../../supporting-win-back-offers-in-your-app.md)
- [Testing a subscription bundle or suite in Xcode](../../../testing-a-subscription-bundle-or-suite-in-xcode.md)
- [Testing the manage subscriptions sheet in Xcode](../../../testing-managing-subscriptions-in-xcode.md)

## See Also

### Getting the renewal or expiration state
- [let state: Product.SubscriptionInfo.RenewalState](../status-swift.struct/state.md)
  The renewal state of the auto-renewable subscription.
- [let autoRenewPreference: String?](./autorenewpreference.md)
  The product ID of the auto-renewable subscription that will automatically renew.
- [let expirationReason: Product.SubscriptionInfo.RenewalInfo.ExpirationReason?](./expirationreason-swift.property.md)
  The reason the auto-renewable subscription expired.
- [Product.SubscriptionInfo.RenewalInfo.ExpirationReason](./expirationreason-swift.struct.md)
  The reasons for auto-renewable subscription expirations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalinfo/willautorenew)*