# App Store Server Notifications changelog

**Framework**: App Store Server Notifications  
**Role**: Article

Learn about changes to the App Store Server Notifications service.

## Overview

App Store Server Notifications has two versions of notifications. Version 1 notifications and the [`App Store Server Notifications V1`](./app-store-server-notifications-v1.md) endpoint are deprecated. Instead, implement the [`App Store Server Notifications V2`](./app-store-server-notifications-v2.md) endpoint on your server to receive version 2 notifications.

To set up your server to receive notifications, see [Enabling App Store Server Notifications](./enabling-app-store-server-notifications.md). Use this changelog to learn about feature updates, version information, deprecations, and removals for App Store Server Notifications.

### December 16, 2026

**New features**

- Added the [`bundleTransactionId`](./bundletransactionid.md), [`bundleOriginalTransactionId`](./bundleoriginaltransactionid.md), [`bundleProductId`](./bundleproductid.md), and [`bundleSubscriptionGroupIdentifier`](./bundlesubscriptiongroupidentifier.md) fields to the [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md) and the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md), to support subscription bundles and suites.
- Added the [`willUnbundle`](./willunbundle.md) field to the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md), which indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription. This field doesn’t apply to subscription suites.
- Updated [`previousOriginalTransactionId`](./previousoriginaltransactionid.md) to also identify the subscription that a customer replaces when they upgrade a standalone subscription into a subscription bundle, and when they leave a bundle and return to a standalone subscription.
- Added the value `2` to [`revocationReason`](./revocationreason.md), for a transaction the App Store revokes because the customer upgraded to a subscription bundle, and the value `6` to [`expirationIntent`](./expirationintent.md), for a subscription that expires because the customer left a bundle. Neither value applies to subscription suites.
- Added the `BUNDLE_PLAN_CHANGE` value to [`subtype`](./subtype.md), which can appear in notifications with the `SUBSCRIBED`, `REFUND`, `DID_CHANGE_RENEWAL_STATUS`, and `EXPIRED` [`notificationType`](./notificationtype.md) values, for a subscription that moves into or out of a subscription bundle. This subtype doesn’t apply to subscription suites.
- The `DID_CHANGE_RENEWAL_PREF` [`notificationType`](./notificationtype.md), with an `UPGRADE` or `DOWNGRADE` [`subtype`](./subtype.md), now also reports a customer’s change of plan between two subscription bundles, or between two subscription suites, that share a [`bundleSubscriptionGroupIdentifier`](./bundlesubscriptiongroupidentifier.md). The [`bundleProductId`](./bundleproductid.md) in the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md) identifies the bundle or suite that the subscription renews into.
- The `SUBSCRIBED` [`notificationType`](./notificationtype.md), with an `INITIAL_BUY` or `RESUBSCRIBE` [`subtype`](./subtype.md), now also reports a subscription bundle or subscription suite purchase. The App Store sends this notification for each subscription the bundle or suite includes, each reporting that subscription’s own [`productId`](./productid.md).

### November 17, 2026

**New features**

- Added the [`advancedCommerceSeatPriceTiers`](./advancedcommerceseatpricetiers.md) array, which contains [`advancedCommerceSeatPriceTier`](./advancedcommerceseatpricetier.md) objects, to [`advancedCommerceTransactionItem`](./advancedcommercetransactionitem.md) and [`advancedCommerceRenewalItem`](./advancedcommercerenewalitem.md) to support multiseat subscriptions in the [Advanced Commerce API](../AdvancedCommerceAPI/AdvancedCommerceAPI.md). Each tier includes the [`advancedCommerceMaximumSeatQuantity`](./advancedcommercemaximumseatquantity.md) and [`advancedCommerceTierPrice`](./advancedcommercetierprice.md) fields.
- Added the [`advancedCommerceRevokedSeatQuantity`](./advancedcommercerevokedseatquantity.md) field to [`advancedCommerceRefund`](./advancedcommercerefund.md).
- Added the [`advancedCommercePartners`](./advancedcommercepartners.md) array, which contains [`advancedCommercePartner`](./advancedcommercepartner.md) objects, to [`advancedCommerceTransactionItem`](./advancedcommercetransactionitem.md) and [`advancedCommerceRenewalItem`](./advancedcommercerenewalitem.md) to provide partner attribution for an item. Each partner includes the [`advancedCommercePartnerId`](./advancedcommercepartnerid.md) and [`advancedCommercePartnerName`](./advancedcommercepartnername.md) fields.
- Added the [`advancedCommerceBundleItem`](./advancedcommercebundleitem.md) object to [`advancedCommerceTransactionItem`](./advancedcommercetransactionitem.md) and [`advancedCommerceRenewalItem`](./advancedcommercerenewalitem.md) to describe the individual item in a bundle subscription.

### November 4, 2026

**New features**

- Added the value `5` to [`offerType`](./offertype.md) to indicate a retention offer.

### November 3, 2026

**New features**

- Added the `UNCLAIM_SEATS` value to [`notificationType`](./notificationtype.md), and the [`unclaimInfo`](./unclaiminfo.md) field to [`responseBodyV2DecodedPayload`](./responsebodyv2decodedpayload.md), with the [`unclaimSeatIds`](./unclaimseatids.md) field, to support Group Purchases subscriptions with developer-hosted invitations.
- Added the `INCREASE_QUANTITY` and `DECREASE_QUANTITY` values to [`subtype`](./subtype.md) for the `DID_CHANGE_RENEWAL_PREF` notification type, and the `SEATS` value for the `REFUND` notification type, to report changes to the number of seats in a multiseat purchase.
- Added the `multiSeatInfo` and [`additionalTransactionReason`](./additionaltransactionreason.md) fields to the [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md), and the `multiSeatInfo` and [`renewalQuantity`](./renewalquantity.md) fields to the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md), to describe the seats in a multiseat purchase.
- Added the [`TransactionMultiSeatInfo`](./transactionmultiseatinfo.md), [`RenewalMultiSeatInfo`](./renewalmultiseatinfo.md), and [`MultiSeatPriceTier`](./multiseatpricetier.md) data types, and the [`invitationManagement`](./invitationmanagement.md), [`tierPrice`](./tierprice.md), [`tierQuantity`](./tierquantity.md), and [`revokedSeatQuantity`](./revokedseatquantity.md) fields.
- The App Store also sends a `REVOKE` notification when a customer loses access to a subscription that they have through a group.

### October 23, 2026

**New features**

- The `ASSIGNED` value of [`inAppOwnershipType`](./inappownershiptype.md) and the `ASSIGNMENT_REVOKE` value of [`revocationType`](./revocationtype.md) are now available in both the sandbox and production environments, for subscriptions that organizations assign to customers.

### October 1, 2026

**New features**

- Updated [`tokenType`](./tokentype.md) to include the `CORE_TECHNOLOGY` token type.

### September 28, 2026

**New features**

- Added the `ASSIGNED` value to [`inAppOwnershipType`](./inappownershiptype.md), and the `ASSIGNMENT_REVOKE` value to [`revocationType`](./revocationtype.md), to support multiseat purchases, which let organizations and groups buy your subscriptions in bulk. These values are only available in the sandbox environment.
- The App Store sends a `REVOKE` notification when an organization removes a subscription that it assigned to a customer. In this case, the [`revocationType`](./revocationtype.md) in the transaction is `ASSIGNMENT_REVOKE`.
- The [`quantity`](./quantity.md) field also reports the number of seats for a subscription that a customer buys as a multiseat purchase.

### April 27, 2026

**New features**

- Added the following fields to support monthly subscriptions with a 12-month commitment: [`TransactionCommitmentInfo`](./transactioncommitmentinfo.md) and [`billingPlanType`](./billingplantype.md) in [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md); [`RenewalCommitmentInfo`](./renewalcommitmentinfo.md) and [`renewalBillingPlanType`](./renewalbillingplantype.md) in [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md).

### December 10, 2025

**New features**

- Added the [`revocationType`](./revocationtype.md) and [`revocationPercentage`](./revocationpercentage.md) fields to the [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md).
- Added the [`advancedCommercePriceIncreaseInfo`](./advancedcommercepriceincreaseinfo.md) object, and [`advancedCommercePriceIncreaseInfoDependentSKU`](./advancedcommercepriceincreaseinfodependentsku.md), [`advancedCommercePriceIncreaseInfoStatus`](./advancedcommercepriceincreaseinfostatus.md), [`advancedCommercePriceIncreaseInfoPrice`](./advancedcommercepriceincreaseinfoprice.md), fields to the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md).

### November 4, 2025

**New features**

- Updated the [`responseBodyV2DecodedPayload`](./responsebodyv2decodedpayload.md) to include the new payload object, [`appData`](./appdata.md).
- Added the notification type `RESCIND_CONSENT` to [`notificationType`](./notificationtype.md).

### October 29, 2025

**New features**

- Added the `ONE_TIME` value to [`offerDiscountType`](./offerdiscounttype.md) to indicate In-App Purchase offer codes.

### June 26, 2025

**New features**

- Added the `ACTIVE_TOKEN_REMINDER` and `CREATED` values to [`subtype`](./subtype.md), which can appear in notifications with an `EXTERNAL_PURCHASE_TOKEN` [`notificationType`](./notificationtype.md).
- Updated [`externalPurchaseToken`](./externalpurchasetoken.md) to include the new fields [`tokenType`](./tokentype.md) and [`tokenExpirationDate`](./tokenexpirationdate.md).

### May 27, 2025

**New features**

- The `ONE_TIME_CHARGE` [`notificationType`](./notificationtype.md) is now available in the production environment.

### March 24, 2025

**New features**

- Added the notification types `METADATA_UPDATE` and `MIGRATE` to [`notificationType`](./notificationtype.md).
- Added the [`previousOriginalTransactionId`](./previousoriginaltransactionid.md) field to the [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md).

### February 21, 2025

**New features**

- Updated the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md) and [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md) to include the new [`appTransactionId`](./apptransactionid.md) and [`offerPeriod`](./offerperiod.md) fields.
- Updated the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md) to include the [`appAccountToken`](./appaccounttoken.md) field.

### January 17, 2025

**New features**

- Added support for the [Advanced Commerce API](../AdvancedCommerceAPI/AdvancedCommerceAPI.md).

### July 8, 2024

**New features**

- Updated the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md) to include the new field [`eligibleWinBackOfferIds`](./eligiblewinbackofferids.md).
- Added the win-back offer type to [`offerType`](./offertype.md).

### June 10, 2024

**New features**

- Added the notification type `ONE_TIME_CHARGE` to [`notificationType`](./notificationtype.md). This notification type is currently available only in the sandbox environment.
- Added the fields [`renewalPrice`](../AppStoreServerAPI/renewalprice.md), [`currency`](./currency.md), and [`offerDiscountType`](./offerdiscounttype.md) to the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md).

### April 11, 2024

**New features**

- Added the [`consumptionRequestReason`](./consumptionrequestreason.md) to the [`data`](./data.md) object.
- The `CONSUMPTION_REQUEST` [`notificationType`](./notificationtype.md) added notifications for refund requests for auto-renewable subscriptions.

### March 12, 2024

**New features**

- The type of the [`price`](./price.md) field changed from `int32` to `int64`.

### February 29, 2024

**New features**

- Added a new [`notificationType`](./notificationtype.md):  `EXTERNAL_PURCHASE_TOKEN` and a [`subtype`](./subtype.md): `UNREPORTED`.
- Updated the [`responseBodyV2DecodedPayload`](./responsebodyv2decodedpayload.md) to include the new payload object, [`externalPurchaseToken`](./externalpurchasetoken.md).
- Added the types [`externalPurchaseId`](./externalpurchaseid.md) and [`tokenCreationDate`](./tokencreationdate.md).

### January 23, 2024

**New features**

- Changed the notification type the App Store server sends when a customer redeems a subscription offer for an inactive subscription to the `SUBSCRIBED` [`notificationType`](./notificationtype.md). The App Store server only sends the `OFFER_REDEEMED` notification type when customers redeem an offer on an active subscription.

### October 26, 2023

**New features**

- Added new properties in the [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md) object: [`price`](./price.md), [`currency`](./currency.md), and [`offerDiscountType`](./offerdiscounttype.md).

### June 5, 2023

**New features**

- Added a new version 2 [`notificationType`](./notificationtype.md), `REFUND_REVERSED`.
- Added the following new fields in the transaction decoded payload, [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md): [`storefront`](./storefront.md), [`storefrontId`](./storefrontid.md), and [`transactionReason`](./transactionreason.md).
- Added the `renewalDate` field in the renewal info decoded payload, [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md).
- Added a subscription [`status`](./status.md) field in the [`data`](./data.md) object of the [`responseBodyV2DecodedPayload`](./responsebodyv2decodedpayload.md).
- The [`responseBodyV1`](./responsebodyv1.md) now includes a `deprecation` field.

**Deprecations**

- The [`App Store Server Notifications V1`](./app-store-server-notifications-v1.md) endpoint and version 1 notifications are deprecated. Implement the [`App Store Server Notifications V2`](./app-store-server-notifications-v2.md) endpoint on your server to receive version 2 notifications instead.

### January 30, 2023

**New features**

- Added a new notification type for App Store Server Notifications 2 that consists of the [`notificationType`](./notificationtype.md) value `RENEWAL_EXTENSION` and [`subtype`](./subtype.md) values of `SUMMARY` and `FAILURE`. This notification provides information when you extend the subscription renewal date for all active subscribers, based on a product identifier. For more information, see [`Extend Subscription Renewal Dates for All Active Subscribers`](../AppStoreServerAPI/extend-subscription-renewal-dates-for-all-active-subscribers.md) in the [App Store Server API](../AppStoreServerAPI/AppStoreServerAPI.md).
- Updated the [`responseBodyV2DecodedPayload`](./responsebodyv2decodedpayload.md) to include the new [`summary`](./summary.md) object, which appears in the payload for a `RENEWAL_EXTENSION` notification with a `SUMMARY` [`subtype`](./subtype.md).

### November 7, 2022

**New features**

- Added the `PRODUCT_NOT_FOR_SALE` [`subtype`](./subtype.md) for the `EXPIRED` [`notificationType`](./notificationtype.md).

### June 6, 2022

**New features**

- App Store Server Notifications 2 supports sending a `TEST` notification. For more information, see [`notificationType`](./notificationtype.md), and the endpoints [`Request a Test Notification`](../AppStoreServerAPI/request-a-test-notification.md) and [`Get Test Notification Status`](../AppStoreServerAPI/get-test-notification-status.md) in the [App Store Server API](../AppStoreServerAPI/AppStoreServerAPI.md).

### May 12, 2022

**New features**

- In App Store Server Notifications 2, the notification subtype `ACCEPTED` is now sent when the App Store notifies the customer of an auto-renewable subscription price increase that doesn’t require customer consent. This notification subtype is available only in version 2 notifications. For more information, see [`subtype`](./subtype.md).

### October 21, 2021 - version 2

**New features**

- [`App Store Server Notifications V2`](./app-store-server-notifications-v2.md) is available, and version 1 is still supported. For information about the notifications sent in version 2, see [`notificationType`](./notificationtype.md), `substate`, and [`responseBodyV2`](./responsebodyv2.md).
- For information about the notifications sent in version 1, see [`notification_type`](./notification_type.md) and [`responseBodyV1`](./responsebodyv1.md) (previously named `responseBody`).

### March 10, 2021

**Deprecations**

- In [App Store Server Notifications Version 1](./app-store-server-notifications-version-1.md), the following notification type and top-level objects are deprecated and removed: `RENEWAL,latest_receipt`, `latest_receipt_info`, `latest_expired_receipt`, and `latest_expired_receipt_info`. For more information, see [`responseBodyV1`](./responsebodyv1.md) and [`notification_type`](./notification_type.md).

### November 21, 2019 - version 1

**New features**

- App Store Server Notifications is available.

## See Also

### Essentials
- [Enabling App Store Server Notifications](./enabling-app-store-server-notifications.md)
  Configure your server and provide an HTTPS URL to receive notifications about in-app purchase events and unreported external purchase tokens.
- [Receiving App Store Server Notifications](./receiving-app-store-server-notifications.md)
  Implement server-side code to receive and parse notification posts.
- [Responding to App Store Server Notifications](./responding-to-app-store-server-notifications.md)
  Send HTTP status codes to indicate the success of a notification post.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/app-store-server-notifications-changelog)*