# init(marketingContent:label:)

**Framework**: StoreKit  
**Kind**: init  
**Role**: Initializer

Creates a billing plan type group set with custom marketing content and labels for each billing plan type.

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
@preconcurrency init(@ViewBuilder marketingContent: @escaping (SubscriptionInfo.BillingPlanType) -> MarketingContent, @ViewBuilder label: @escaping (SubscriptionInfo.BillingPlanType) -> Label)
```

## Parameters

- `marketingContent`: A view builder that provides marketing content for each billing plan type.
- `label`: A view builder that provides a label for each billing plan type.

## See Also

### Creating billing plan type group sets
- [init()](./init%28%29.md)
  Creates a billing plan type group set with automatic marketing content and default labels for each billing plan type.
- [init(marketingContent: (SubscriptionInfo.BillingPlanType) -> MarketingContent)](./init%28marketingcontent%29.md)
  Creates a billing plan type group set with custom marketing content and default labels for each billing plan type.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/subscriptionbillingplantypegroupset/init(marketingcontent:label:))*