# Product.SubscriptionInfo.PricingTerms.PricingModel.singlePrice(_:)

**Framework**: StoreKit  
**Kind**: case  
**Role**: Case

A pricing model that uses a single price for the subscription.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
case singlePrice(Product.SubscriptionInfo.PricingTerms.SinglePrice)
```

## Mentions

- [Supporting multiseat purchases in your app](../../../../supporting-multiseat-purchases-in-your-app.md)

## Discussion

A subscription that a customer buys individually uses this pricing model. The associated [`Product.SubscriptionInfo.PricingTerms.SinglePrice`](../singleprice.md) value contains the price, the renewal period, and the commitment details.

## See Also

### Identifying the pricing model
- [case seatBased(Product.SubscriptionInfo.PricingTerms.SeatBasedPricing)](./seatbased%28_%29.md)
  A pricing model that uses per-seat prices from one or more price tiers.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/pricingmodel-swift.enum/singleprice(_:))*