# Transaction data types

**Framework**: App Store Server Notifications  
**Role**: API Collection

Refer to these data types for decoded transaction and renewal information payloads.

## Topics

### Environment
- [type environment](./environment.md)
  The server environment, either sandbox or production.
### Transaction identifiers
- [type originalTransactionId](./originaltransactionid.md)
  The original transaction identifier of a purchase.
- [type transactionId](./transactionid.md)
  The unique identifier for a transaction, such as an In-App Purchase, restored purchase, or subscription renewal.
- [type webOrderLineItemId](./weborderlineitemid.md)
  The unique identifier of subscription purchase events across devices, including subscription renewals.
- [type previousOriginalTransactionId](./previousoriginaltransactionid.md)
  The original transaction identifier of the subscription that this subscription replaces.
- [type bundleTransactionId](./bundletransactionid.md)
  The unique identifier of the transaction for the bundle that includes this product.
- [type bundleOriginalTransactionId](./bundleoriginaltransactionid.md)
  The transaction identifier of the original purchase of the bundle that includes this product.
### App transaction identifier
- [type appTransactionId](./apptransactionid.md)
  The unique identifier of the app download transaction.
### App information
- [type appAppleId](./appappleid.md)
  The unique identifier of an app in the App Store.
- [type bundleId](./bundleid.md)
  The bundle identifier of an app.
### Account information
- [type appAccountToken](./appaccounttoken.md)
  A UUID that associates the transaction with a customer on your service.
### Product information
- [type productId](./productid.md)
  The product identifier of the In-App Purchase.
- [type type](./type.md)
  The product type of the In-App Purchase.
- [type subscriptionGroupIdentifier](./subscriptiongroupidentifier.md)
  The identifier of the subscription group that the subscription belongs to.
- [type quantity](./quantity.md)
  The number of products or seats the customer purchased.
### Product price and currency
- [type price](./price.md)
  The price, in milliunits, of the In-App Purchase that the system records in the transaction.
- [type currency](./currency.md)
  The three-letter ISO 4217 currency code for the price of the product.
### Storefront information
- [type storefront](./storefront.md)
  The three-letter code that represents the country or region associated with the App Store storefront for the purchase.
- [type storefrontId](./storefrontid.md)
  An Apple-defined value that uniquely identifies an App Store storefront.
### Offers
- [type eligibleWinBackOfferIds](./eligiblewinbackofferids.md)
  An array of win-back offer identifiers that a customer is eligible to redeem, which sorts the identifiers to present the better offers first.
- [type offerIdentifier](./offeridentifier.md)
  The string identifier of an offer that you create in App Store Connect.
- [type offerPeriod](./offerperiod.md)
  The duration of the offer.
- [type offerType](./offertype.md)
  The type of offer.
- [type offerDiscountType](./offerdiscounttype.md)
  The payment mode for a discount offer on an In-App Purchase.
### Purchase dates
- [type originalPurchaseDate](./originalpurchasedate.md)
  The purchase date of the transaction associated with the original transaction identifier.
- [type purchaseDate](./purchasedate.md)
  The time that the App Store charged the customer’s account for a purchase, a restored product, a subscription, or a subscription renewal after a lapse.
- [type recentSubscriptionStartDate](./recentsubscriptionstartdate.md)
  The earliest start date of a subscription in a series of auto-renewable subscription purchases that ignores all lapses of paid service shorter than 60 days.
### Billing status
- [type isInBillingRetryPeriod](./isinbillingretryperiod.md)
  A Boolean value that indicates whether the App Store is attempting to automatically renew a subscription that expired due to a billing issue.
- [type gracePeriodExpiresDate](./graceperiodexpiresdate.md)
  The time when the billing grace period for a subscription renewal expires.
### Subscription renewal and expiration
- [type autoRenewStatus](./autorenewstatus.md)
  The renewal status for an auto-renewable subscription.
- [type autoRenewProductId](./autorenewproductid.md)
  The identifier of the product that renews at the next billing period.
- [type billingPlanType](./billingplantype.md)
- [type expirationIntent](./expirationintent.md)
  The reason an auto-renewable subscription expired.
- [type expiresDate](./expiresdate.md)
  The UNIX time, in milliseconds, an auto-renewable subscription purchase expires or renews.
- [type isUpgraded](./isupgraded.md)
  A Boolean value that indicates whether the customer upgraded to another subscription.
- [type renewalBillingPlanType](./renewalbillingplantype.md)
- [type renewalDate](./renewaldate.md)
  The UNIX time, in milliseconds, when the most recent auto-renewable subscription purchase expires.
- [type renewalPrice](./renewalprice.md)
  The renewal price, in milliunits, of the auto-renewable subscription that renews at the next billing period.
### Monthly subscriptions with 12-month commitments
- [object TransactionCommitmentInfo](./transactioncommitmentinfo.md)
- [type billingPeriodNumber](./billingperiodnumber.md)
- [type commitmentExpiresDate](./commitmentexpiresdate.md)
- [type commitmentPrice](./commitmentprice.md)
- [type totalBillingPeriods](./totalbillingperiods.md)
- [object RenewalCommitmentInfo](./renewalcommitmentinfo.md)
- [type commitmentAutoRenewProductId](./commitmentautorenewproductid.md)
- [type commitmentAutoRenewStatus](./commitmentautorenewstatus.md)
- [type commitmentRenewalBillingPlanType](./commitmentrenewalbillingplantype.md)
- [type commitmentRenewalDate](./commitmentrenewaldate.md)
- [type commitmentRenewalPrice](./commitmentrenewalprice.md)
### Bundles and suites
- [type bundleProductId](./bundleproductid.md)
  The product identifier of the bundle that includes this product.
- [type bundleSubscriptionGroupIdentifier](./bundlesubscriptiongroupidentifier.md)
  The subscription group identifier of the bundle that includes this product.
- [type willUnbundle](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription.
### Multiseat purchases
- [object TransactionMultiSeatInfo](./transactionmultiseatinfo.md)
  Information about the seats in a transaction for a subscription that a customer buys as a multiseat purchase.
- [type invitationManagement](./invitationmanagement.md)
  A value that indicates whether Apple or your app hosts the invitations to the seats of a multiseat purchase.
- [type additionalTransactionReason](./additionaltransactionreason.md)
  The reason that more than one transaction represents a subscription period.
- [object MultiSeatPriceTier](./multiseatpricetier.md)
  A price per seat, and the number of seats at that price, in a subscription that a customer buys as a multiseat purchase.
- [type tierPrice](./tierprice.md)
  The price per seat, in milliunits, for a price tier of a subscription that a customer buys as a multiseat purchase.
- [type tierQuantity](./tierquantity.md)
  The number of seats at the price of a price tier.
- [type revokedSeatQuantity](./revokedseatquantity.md)
  The number of seats in a transaction that a seat-based refund revoked.
- [object RenewalMultiSeatInfo](./renewalmultiseatinfo.md)
  Information about the seats in the next renewal of a subscription that renews as a multiseat purchase.
- [type renewalQuantity](./renewalquantity.md)
  The number of seats in the next renewal of an auto-renewable subscription.
### Transaction ownership
- [type inAppOwnershipType](./inappownershiptype.md)
  A string that describes whether the transaction was purchased by the customer, or is available to them through Family Sharing, an organization, or a group.
### Price increase status
- [type priceIncreaseStatus](./priceincreasestatus.md)
  The status that indicates whether an auto-renewable subscription is subject to a price increase.
### Revocations
- [type revocationDate](./revocationdate.md)
  The UNIX time, in milliseconds, that the App Store refunded the transaction or revoked it from Family Sharing.
- [type revocationPercentage](./revocationpercentage.md)
  The percentage, in milliunits, of the transaction that the App Store has refunded or revoked.
- [type revocationReason](./revocationreason.md)
  The reason that the App Store refunded the transaction or revoked it from Family Sharing.
- [type revocationType](./revocationtype.md)
  The type of the refund or revocation that applies to the transaction.
### Transaction reason
- [type transactionReason](./transactionreason.md)
  The cause of a purchase transaction, which indicates whether it’s a customer’s purchase or a renewal for an auto-renewable subscription that the system initiates.
### JWS signature date
- [type signedDate](./signeddate.md)
  The UNIX time, in milliseconds, that the App Store signed the JSON Web Signature data.
### Advanced Commerce API data
- [Data types for Advanced Commerce API](./advancedcommerce-datatypes.md)
  Objects and data types for transaction that use the Advanced Commerce API.

## See Also

### JWS header and payload data types
- [object JWSTransactionDecodedPayload](./jwstransactiondecodedpayload.md)
  A decoded payload that contains transaction information.
- [object JWSRenewalInfoDecodedPayload](./jwsrenewalinfodecodedpayload.md)
  A decoded payload containing subscription renewal information for an auto-renewable subscription.
- [object JWSDecodedHeader](./jwsdecodedheader.md)
  A decoded JSON Web Signature header containing transaction or renewal information.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/transaction-data-types)*