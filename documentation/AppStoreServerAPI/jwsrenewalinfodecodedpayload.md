# JWSRenewalInfoDecodedPayload

**Framework**: App Store Server API  
**Kind**: dictionary  
**Role**: Object

A decoded payload containing subscription renewal information for an auto-renewable subscription.

**Availability**:
- App Store Server API 1.0+

## Declaration

```
object JWSRenewalInfoDecodedPayload
```

## Mentions

- [App Store Server API changelog](./app-store-server-api-changelog.md)

## Properties

- `appAccountToken` (appAccountToken): A UUID you create at the time of purchase that associates the transaction with a customer on your own service. This is the token that applies to the upcoming renewal transaction. If your app doesn’t provide an `appAccountToken`, this field is omitted. For more information, see [`appAccountToken(_:)`](../StoreKit/product/purchaseoption/appaccounttoken%28_%29.md). If you’re using the [Advanced Commerce API](../AdvancedCommerceAPI/AdvancedCommerceAPI.md), see [`RequestInfo`](../AdvancedCommerceAPI/requestinfo.md).
- `appTransactionId` (appTransactionId): The unique identifier of the app download transaction.
- `autoRenewProductId` (autoRenewProductId): The identifier of the product that renews at the next billing period.
- `autoRenewStatus` (autoRenewStatus): The renewal status of the auto-renewable subscription.
- `bundleOriginalTransactionId` (bundleOriginalTransactionId): The transaction identifier of the original purchase of the bundle that includes this product.
- `bundleProductId` (bundleProductId): The product identifier of the bundle that includes this product.
- `bundleSubscriptionGroupIdentifier` (bundleSubscriptionGroupIdentifier): The subscription group identifier of the bundle that includes this product.
- `bundleTransactionId` (bundleTransactionId): The unique identifier of the transaction for the bundle that includes this product.
- `currency` (currency): The currency code for the `renewalPrice` of the subscription.
- `commitmentInfo` (RenewalCommitmentInfo): Information about the renewal of the commitment, such as whether it renews and its renewal price, for a monthly subscription with a 12-month commitment.
- `eligibleWinBackOfferIds` (eligibleWinBackOfferIds): The list of win-back offer IDs that the customer is eligible for.
- `environment` (environment): The server environment, either sandbox or production.
- `expirationIntent` (expirationIntent): The reason the subscription expired.
- `gracePeriodExpiresDate` (gracePeriodExpiresDate): The time when the Billing Grace Period for subscription renewals expires.
- `isInBillingRetryPeriod` (isInBillingRetryPeriod): A Boolean value that indicates whether the App Store is attempting to automatically renew the expired subscription.
- `multiSeatInfo` (RenewalMultiSeatInfo): Information about the seats in the next renewal. This field is present only if the subscription renews as a multiseat purchase.
- `offerDiscountType` (offerDiscountType): The payment mode you configure for the offer.
- `offerIdentifier` (offerIdentifier): The offer code or the promotional offer identifier.
- `offerPeriod` (offerPeriod): The duration of the offer.
- `offerType` (offerType): The type of subscription offer.
- `originalTransactionId` (originalTransactionId): The transaction identifier of the original purchase associated with this transaction.
- `priceIncreaseStatus` (priceIncreaseStatus): The status that indicates whether the auto-renewable subscription is subject to a price increase.
- `productId` (productId): The product identifier of the In-App Purchase.
- `recentSubscriptionStartDate` (recentSubscriptionStartDate): The earliest start date of the auto-renewable subscription in a series of subscription purchases that ignores all lapses of paid service that are 60 days or fewer.
- `renewalBillingPlanType` (renewalBillingPlanType): The billing plan of the subscription’s next renewal, either billed up front or billed monthly with a 12-month commitment.
- `renewalDate` (renewalDate): The UNIX time, in milliseconds, when the most recent auto-renewable subscription purchase expires.
- `renewalPrice` (renewalPrice): The renewal price, in milliunits, of the auto-renewable subscription that renews at the next billing period.
- `renewalQuantity` (renewalQuantity): The number of seats that renew at the next renewal date.
- `signedDate` (signedDate): The UNIX time, in milliseconds, that the App Store signed the JSON Web Signature (JWS) data.
- `willUnbundle` (willUnbundle): A Boolean value that indicates the bundle doesn’t renew at the next renewal date, and the standalone subscription your app contributes to the bundle begins or resumes instead.
- `advancedCommerceInfo` (advancedCommerceRenewalInfo): Renewal information that is present only for Advanced Commerce SKUs.

## See Also

### JWS headers and payloads
- [object JWSDecodedHeader](./jwsdecodedheader.md)
  A decoded JSON Web Signature (JWS) header containing transaction or renewal information.
- [type JWSAppTransaction](./jwsapptransaction.md)
  App transaction information signed by the App Store, in JSON Web Signature (JWS) Compact Serialization format.
- [object JWSAppTransactionDecodedPayload](./jwsapptransactiondecodedpayload.md)
  A decoded payload that contains app transaction information.
- [type JWSTransaction](./jwstransaction.md)
  Transaction information signed by the App Store, in JSON Web Signature (JWS) Compact Serialization format.
- [object JWSTransactionDecodedPayload](./jwstransactiondecodedpayload.md)
  A decoded payload that contains transaction information.
- [type JWSRenewalInfo](./jwsrenewalinfo.md)
  Subscription renewal information, signed by the App Store, in JSON Web Signature (JWS) format.
- [Data types](./data-types.md)
  Refer to these data types for decoded transaction and renewal information payloads.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/jwsrenewalinfodecodedpayload)*