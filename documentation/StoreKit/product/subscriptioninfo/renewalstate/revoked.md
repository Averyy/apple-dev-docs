# revoked

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

The App Store has revoked the customer’s access to the subscription group.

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
static let revoked: Product.SubscriptionInfo.RenewalState
```

## Mentions

- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../../../testing-a-subscription-bundle-or-suite-in-xcode.md)

## See Also

### Getting the renewal state
- [static let subscribed: Product.SubscriptionInfo.RenewalState](./subscribed.md)
  The customer is currently subscribed.
- [static let expired: Product.SubscriptionInfo.RenewalState](./expired.md)
  The subscription expired.
- [static let inBillingRetryPeriod: Product.SubscriptionInfo.RenewalState](./inbillingretryperiod.md)
  The subscription is in a billing retry period.
- [static let inGracePeriod: Product.SubscriptionInfo.RenewalState](./ingraceperiod.md)
  The subscription is in a billing grace period state.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/renewalstate/revoked)*