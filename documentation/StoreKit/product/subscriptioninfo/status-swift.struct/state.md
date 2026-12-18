# state

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The renewal state of the auto-renewable subscription.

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
let state: Product.SubscriptionInfo.RenewalState
```

## Mentions

- [Testing billing retry and the billing grace period in Xcode](../../../testing-billing-retry-and-grace-periods-in-xcode.md)
- [Testing the manage subscriptions sheet in Xcode](../../../testing-managing-subscriptions-in-xcode.md)
- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../../../merchandising-suites.md)

## See Also

### Getting the renewal or expiration state
- [let autoRenewPreference: String?](../renewalinfo/autorenewpreference.md)
  The product ID of the auto-renewable subscription that will automatically renew.
- [let willAutoRenew: Bool](../renewalinfo/willautorenew.md)
  A Boolean value that indicates whether the subscription automatically renews in the next period.
- [let expirationReason: Product.SubscriptionInfo.RenewalInfo.ExpirationReason?](../renewalinfo/expirationreason-swift.property.md)
  The reason the auto-renewable subscription expired.
- [Product.SubscriptionInfo.RenewalInfo.ExpirationReason](../renewalinfo/expirationreason-swift.struct.md)
  The reasons for auto-renewable subscription expirations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.struct/state)*