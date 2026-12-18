# Testing a promotional offer in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify your app’s promotional offer eligibility logic, and the offer the transaction reports.

## Overview

For this test scenario, assume your app determines that customers become eligible for a promotional offer when their subscription expires. Speed up the rate of time in the test environment so the subscription expires, and then test your app’s offer eligibility logic.

In production, your server signs a promotional offer and your app passes the signature with the purchase. In the Xcode testing environment you don’t need a signature: pass [`promotionalOffer(id:)`](./product/purchaseoption/promotionaloffer%28id%29.md) with an offer identifier from your StoreKit configuration file. The signed purchase options, [`promotionalOffer(_:compactJWS:)`](./product/purchaseoption/promotionaloffer%28_,compactjws%29.md) and [`promotionalOffer(offerID:keyID:nonce:signature:timestamp:)`](./product/purchaseoption/promotionaloffer%28offerid,keyid,nonce,signature,timestamp%29.md), are the ones your app uses in production and in the sandbox environment.

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Add an auto-renewable subscription to your StoreKit configuration file, along with a promotional offer for it.
- In your app, buy a subscription in the same subscription group, so that the customer is eligible for a promotional offer.

### Test a promotional offer

To test a promotional offer, run your app in the Xcode environment and follow these steps:

1. In Xcode, select the StoreKit configuration file in the Project navigator, and then choose Editor > Subscription Renewal Rate > Monthly Renewal Every 30 Seconds.
2. Wait until the subscription expires.
3. In Xcode, choose Editor > Subscription Renewal Rate > Monthly Renewal Every 30 Minutes to reset the renewal rate.
4. In your app, select the option to buy the subscription with the offer.
5. In your code, verify that your app passes [`promotionalOffer(id:)`](./product/purchaseoption/promotionaloffer%28id%29.md) to [`purchase(options:)`](./product/purchase%28options%29.md), with the offer identifier from your StoreKit configuration file.
6. Observe that the system displays the payment sheet with the promotional offer.
7. On the payment sheet, tap Confirm.
8. In your code, verify that the purchase returns [`Product.PurchaseResult.success(_:)`](./product/purchaseresult/success%28_%29.md), and that the transaction’s [`offer`](./transaction/offer-swift.property.md) has a [`type`](./transaction/offer-swift.struct/type.md) of [`promotional`](./transaction/offertype-swift.struct/promotional.md) and a [`id`](./transaction/offer-swift.struct/id.md) that matches the offer identifier you passed.
9. Check that your app delivers the content, and then calls [`finish()`](./transaction/finish%28%29.md).

For more information about the rates of time available in the testing environment, see [`timeRate`](../StoreKitTest/sktestsession/timerate-swift.property.md). Read the offer your app merchandises from the subscription’s [`Product.SubscriptionOffer`](./product/subscriptionoffer.md) values, so your UI shows the same terms the payment sheet shows.

### Reset or rerun the test

To test the same promotional offer purchase again, delete the transaction. In Xcode, choose Debug > StoreKit > Manage Transactions. Select the transaction for the promotional offer purchase, and click Delete.

## See Also

### Offers
- [Testing an introductory offer in Xcode](./testing-an-introductory-offer-in-xcode.md)
  Verify your app’s introductory offer eligibility checks, before and after the customer redeems the offer.
- [Testing an offer code in Xcode](./testing-an-offer-code-in-xcode.md)
  Verify that your app redeems an offer code and reads the resulting transaction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-a-promotional-offer-in-xcode)*