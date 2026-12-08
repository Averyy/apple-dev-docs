# init()

**Framework**: StoreKit  
**Kind**: init  
**Role**: Initializer

Creates a billing plan type group set with automatic marketing content and default labels for each billing plan type.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+

## Declaration

```swift
@MainActor
@preconcurrency init() where Label == AutomaticSubscriptionOptionGroupLabel, MarketingContent == AutomaticSubscriptionStoreMarketingContent
```

## See Also

### Creating billing plan type group sets
- [init(marketingContent: (SubscriptionInfo.BillingPlanType) -> MarketingContent)](./init%28marketingcontent%29.md)
  Creates a billing plan type group set with custom marketing content and default labels for each billing plan type.
- [init(marketingContent: (SubscriptionInfo.BillingPlanType) -> MarketingContent, label: (SubscriptionInfo.BillingPlanType) -> Label)](./init%28marketingcontent,label%29.md)
  Creates a billing plan type group set with custom marketing content and labels for each billing plan type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/subscriptionbillingplantypegroupset/init())*