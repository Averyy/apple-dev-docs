# updates

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

The asynchronous sequence that emits status information when a subscription’s status changes.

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
static var updates: Product.SubscriptionInfo.Status.Statuses { get }
```

## Mentions

- [Testing the manage subscriptions sheet in Xcode](../../../testing-managing-subscriptions-in-xcode.md)
- [Managing Price Increases for Auto-Renewable Subscriptions](../../../managing-price-increases-for-auto-renewable-subscriptions.md)
- [Testing billing retry and the billing grace period in Xcode](../../../testing-billing-retry-and-grace-periods-in-xcode.md)
- [Merchandising subscription bundles in your app](../../../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../../../testing-a-subscription-bundle-or-suite-in-xcode.md)

## See Also

### Monitoring subscription status changes
- [static var all: AsyncStream<(groupID: String, statuses: [Product.SubscriptionInfo.Status])>](./all.md)
- [Product.SubscriptionInfo.Status.Statuses](./statuses.md)
  An asynchronous sequence that listens for new subscription status information.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/status-swift.struct/updates)*