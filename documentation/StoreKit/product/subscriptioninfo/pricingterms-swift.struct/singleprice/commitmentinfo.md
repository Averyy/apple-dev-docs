# commitmentInfo

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The commitment details of the subscription, including the total price across the commitment period.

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
let commitmentInfo: Product.SubscriptionInfo.CommitmentInfo
```

## Discussion

For more information about subscriptions with a commitment, see [Supporting monthly subscriptions with a 12-month commitment](../../../../supporting-monthly-subscriptions-with-a-12-month-commitment.md).

## See Also

### Getting the price details
- [let billingInfo: Product.SubscriptionInfo.BillingInfo](./billinginfo.md)
  The price charged at each billing event, and the period between renewals.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/subscriptioninfo/pricingterms-swift.struct/singleprice/commitmentinfo)*