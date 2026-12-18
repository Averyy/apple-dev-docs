# Testing an introductory offer in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify your app’s introductory offer eligibility checks, before and after the customer redeems the offer.

## Overview

A customer can redeem an introductory offer for a subscription group one time. Rather than inspecting purchase history yourself, read [`isEligibleForIntroOffer`](./product/subscriptioninfo/iseligibleforintrooffer.md) for a subscription, or call [`isEligibleForIntroOffer(for:)`](./product/subscriptioninfo/iseligibleforintrooffer%28for%29.md) with a subscription group identifier to check the whole group at once. Read the terms of the configured offer from [`introductoryOffer`](./product/subscriptioninfo/introductoryoffer.md). If your server determines eligibility instead, your app passes [`introductoryOfferEligibility(compactJWS:)`](./product/purchaseoption/introductoryoffereligibility%28compactjws%29.md) when it starts the purchase.

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Add an auto-renewable subscription to your StoreKit configuration file, along with an introductory offer for it.
- Delete any existing transactions for that subscription. In Xcode, choose Debug > StoreKit > Manage Transactions, select the transactions, and click Delete.

### Test an introductory offer

To test an introductory offer, run your app in the Xcode environment and follow these steps:

1. In your code, verify that [`isEligibleForIntroOffer`](./product/subscriptioninfo/iseligibleforintrooffer.md) is `true` for the subscription.
2. In your app, buy the subscription that has the introductory offer.
3. Observe that the system displays the payment sheet with the introductory offer.
4. On the payment sheet, tap Confirm.
5. In your code, verify that the transaction’s [`offer`](./transaction/offer-swift.property.md) has a [`type`](./transaction/offer-swift.struct/type.md) of [`introductory`](./transaction/offertype-swift.struct/introductory.md).
6. Check that your app delivers the content, and then calls [`finish()`](./transaction/finish%28%29.md).
7. In your code, verify that [`isEligibleForIntroOffer`](./product/subscriptioninfo/iseligibleforintrooffer.md) is now `false`.

### Reset or rerun the test

To run this test again, delete the transaction that contains the introductory offer purchase. In Xcode, choose Debug > StoreKit > Manage Transactions. Select the transaction and click Delete. Deleting the transaction restores eligibility for the offer.

## See Also

### Offers
- [Testing a promotional offer in Xcode](./testing-a-promotional-offer-in-xcode.md)
  Verify your app’s promotional offer eligibility logic, and the offer the transaction reports.
- [Testing an offer code in Xcode](./testing-an-offer-code-in-xcode.md)
  Verify that your app redeems an offer code and reads the resulting transaction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-an-introductory-offer-in-xcode)*