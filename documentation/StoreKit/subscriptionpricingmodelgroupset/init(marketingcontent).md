# init(marketingContent:)

**Framework**: StoreKit  
**Kind**: init  
**Role**: Initializer

Creates a pricing model group set with custom marketing content and default labels for each pricing model.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+

## Declaration

```swift
@MainActor
@preconcurrency init(@ViewBuilder marketingContent: @escaping (SubscriptionInfo.PricingTerms.PricingModel) -> MarketingContent) where Label == AutomaticSubscriptionOptionGroupLabel
```

## Parameters

- `marketingContent`: A view builder that provides marketing content for each pricing model.

## See Also

### Creating pricing model group sets
- [init()](./init%28%29.md)
  Creates a pricing model group set with automatic marketing content and default labels for each pricing model.
- [init(marketingContent: (SubscriptionInfo.PricingTerms.PricingModel) -> MarketingContent, label: (SubscriptionInfo.PricingTerms.PricingModel) -> Label)](./init%28marketingcontent,label%29.md)
  Creates a pricing model group set with custom marketing content and labels for each pricing model.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/subscriptionpricingmodelgroupset/init(marketingcontent:))*