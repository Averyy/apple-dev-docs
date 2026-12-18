# Data types

**Framework**: App Store Server API  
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
  The unique identifier for a transaction, such as an In-App Purchase, restored In-App Purchase, or subscription renewal.
- [type webOrderLineItemId](./weborderlineitemid.md)
  The unique identifier of subscription-purchase events across devices, including renewals.
- [type anyTransactionId](./anytransactionid.md)
  A type that represents an original transaction ID, transaction ID, or app transaction ID.
- [type previousOriginalTransactionId](./previousoriginaltransactionid.md)
  The previous subscription’s original transaction identifier, from before it migrated to the current subscription group.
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
- [type originalApplicationVersion](./originalapplicationversion.md)
  The app version that the customer originally purchased from the App Store.
- [type originalPlatform](./originalplatform.md)
  The platform on which a customer originally purchases an app.
- [type preorderDate](./preorderdate.md)
  The date a customer places an order for the app before it’s available in the App Store, expressed in UNIX time, in milliseconds.
- [type storeType](./storetype.md)
  A string that describes the store the customer obtained the app from.
### Account information
- [type appAccountToken](./appaccounttoken.md)
  The UUID that you generate to associate a customer’s In-App Purchase with its resulting App Store transaction.
### Product information
- [type productId](./productid.md)
  The unique identifier of the product.
- [type type](./type.md)
  The type of In-App Purchase products you can offer in your app.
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
  The three-letter code that represents the country or region associated with the App Store storefront of the purchase.
- [type storefrontId](./storefrontid.md)
  An Apple-defined value that uniquely identifies an App Store storefront.
### Offers
- [type eligibleWinBackOfferIds](./eligiblewinbackofferids.md)
  An array of win-back offer identifiers that a customer is eligible to redeem, which sorts the identifiers with the best offers first.
- [type offerIdentifier](./offeridentifier.md)
  The string identifier of a subscription offer that you create in App Store Connect.
- [type offerPeriod](./offerperiod.md)
  The duration of the offer.
- [type offerType](./offertype.md)
  The type of offer.
- [type offerDiscountType](./offerdiscounttype.md)
  The payment mode for a discount offer on an In-App Purchase.
### Product purchase dates
- [type originalPurchaseDate](./originalpurchasedate.md)
  The purchase date of the transaction associated with the original transaction identifier.
- [type purchaseDate](./purchasedate.md)
  The time that the App Store charged the customer’s account for an In-App Purchase, a restored In-App Purchase, a subscription, or a subscription renewal after a lapse.
- [type recentSubscriptionStartDate](./recentsubscriptionstartdate.md)
  The earliest start date of a subscription in a series of auto-renewable subscription purchases that ignores all lapses of paid service shorter than 60 days.
### Billing status
- [type isInBillingRetryPeriod](./isinbillingretryperiod.md)
  A Boolean value that indicates whether the App Store is attempting to automatically renew an expired subscription.
- [type gracePeriodExpiresDate](./graceperiodexpiresdate.md)
  The time when the Billing Grace Period for subscription renewals expires.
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
  The Boolean value that indicates whether the customer upgraded to another subscription.
- [type renewalBillingPlanType](./renewalbillingplantype.md)
- [type renewalDate](./renewaldate.md)
  The UNIX time, in milliseconds, when the most recent auto-renewable subscription purchase expires.
- [type renewalPrice](./renewalprice.md)
  The renewal price, in milliunits, of the auto-renewable subscription that renews at the next billing period.
- [type status](./status.md)
  The status of an auto-renewable subscription.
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
### Seat management
- [type seatClaimId](./seatclaimid.md)
  The identifier of a seat claim in a group subscription that uses developer-hosted invitations.
- [type availableSeatCount](./availableseatcount.md)
  The number of seats that are available to claim in a group subscription that uses developer-hosted invitations.
- [type totalSeatCount](./totalseatcount.md)
  The total number of seats in a group subscription that uses developer-hosted invitations.
### Group membership
- [object GroupEntry](./groupentry.md)
  The identifier, type, and per-product roles for a group that a customer belongs to.
- [object GroupMemberEntry](./groupmemberentry.md)
  A customer that belongs to a group.
- [object RoleEntry](./roleentry.md)
  A customer’s role for a single product within a group.
- [type groupId](./groupid.md)
  The unique identifier of a group, within the scope of your app.
- [type groupType](./grouptype.md)
  A string that describes the kind of multiseat purchase a customer’s access comes from.
- [type role](./role.md)
  A string that identifies a customer’s role for a product within a group.
- [type limit](./limit.md)
  The maximum number of group members to return in a single response.
### Transaction ownership
- [type inAppOwnershipType](./inappownershiptype.md)
  A string that describes whether the transaction was purchased by the customer, or is available to them through Family Sharing, an organization, or a group.
### Price increase status
- [type priceIncreaseStatus](./priceincreasestatus.md)
  The status that indicates whether an auto-renewable subscription is subject to a price increase.
### Revocation
- [type revocationDate](./revocationdate.md)
  The UNIX time, in milliseconds, that the App Store refunded the transaction or revoked it from Family Sharing.
- [type revocationReason](./revocationreason.md)
  The reason for a revoked transaction.
- [type revocationPercentage](./revocationpercentage.md)
  The percentage, in milliunits, of the transaction that the App Store has refunded or revoked.
- [type revocationType](./revocationtype.md)
  The type of the refund or revocation that applies to the transaction.
### Transaction reason
- [type transactionReason](./transactionreason.md)
  The cause of a purchase transaction, which indicates whether it’s a customer’s purchase or a renewal for an auto-renewable subscription that the system initiates.
### JSON Web Signature (JWS) date
- [type signedDate](./signeddate.md)
  The UNIX time, in milliseconds, that the App Store signed the JSON Web Signature data.
- [type receiptCreationDate](./receiptcreationdate.md)
  The date that the App Store signs a JSON Web Signature (JWS) app transaction.
### Advanced Commerce API data
- [Data types for Advanced Commerce API](./advancedcommerce-datatypes.md)
  Objects and data types for transactions that use the Advanced Commerce API.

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
- [object JWSRenewalInfoDecodedPayload](./jwsrenewalinfodecodedpayload.md)
  A decoded payload containing subscription renewal information for an auto-renewable subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/data-types)*