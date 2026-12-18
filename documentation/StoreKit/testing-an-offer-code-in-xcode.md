# Testing an offer code in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app redeems an offer code and reads the resulting transaction.

## Overview

Your app can present a sheet that customers use to redeem offer codes you configure. Call [`presentOfferCodeRedeemSheet(from:options:)`](./appstore/presentoffercoderedeemsheet%28from,options%29-89agc.md), or [`presentOfferCodeRedeemSheet(from:options:)`](./appstore/presentoffercoderedeemsheet%28from,options%29-gj8m.md) in macOS. Both return the resulting transaction directly as a [`VerificationResult`](./verificationresult.md), and both require iOS 27, iPadOS 27, Mac Catalyst 27, macOS 27, or visionOS 27. The earlier [`presentOfferCodeRedeemSheet(in:)`](./appstore/presentoffercoderedeemsheet%28in%29.md) and [`presentOfferCodeRedeemSheet(from:)`](./appstore/presentoffercoderedeemsheet%28from%29.md) methods, which don’t return a result, are deprecated. Keep a [`updates`](./transaction/updates.md) listener running as well, because StoreKit emits the transaction there if your app can’t process the redemption immediately. For more information, see [Supporting offer codes in your app](./supporting-offer-codes-in-your-app.md).

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Include one auto-renewable subscription in your StoreKit configuration file.
- Configure an offer code for that subscription in your StoreKit configuration file, under the Offer Codes heading.
- In your app, implement a Redeem Offer Code button that presents the redemption sheet, or that uses [`offerCodeRedemption(options:isPresented:onCompletion:)`](../SwiftUI/view/offercoderedemption%28options,ispresented,oncompletion%29.md) if your app uses SwiftUI.
- In your app, start a task that iterates [`updates`](./transaction/updates.md) as soon as your app launches.

### Test an offer code

To test an offer code, run your app in the Xcode environment and follow these steps:

1. In your app, tap Redeem Offer Code.
2. Observe that the system displays the Redeem Offer Code sheet.
3. On the sheet, enter the offer code you configured, and redeem it.
4. Observe that the system displays the payment sheet with the offer applied.
5. On the payment sheet, tap Confirm.
6. In your code, read the [`VerificationResult`](./verificationresult.md) that the redemption sheet returns, and verify that the transaction’s [`offer`](./transaction/offer-swift.property.md) has a [`type`](./transaction/offer-swift.struct/type.md) of [`code`](./transaction/offertype-swift.struct/code.md).
7. Check that your app delivers the content, and then calls [`finish()`](./transaction/finish%28%29.md).

To apply a configured offer code without presenting the redemption sheet, pass [`codeOffer(referenceName:)`](./product/purchaseoption/codeoffer%28referencename%29.md) with the offer code’s reference name from your StoreKit configuration file. That purchase option applies only in the testing environment and needs no signature, which makes it convenient for a purchase you drive from a test suite with [`SKTestSession`](../StoreKitTest/sktestsession.md).

### Reset or rerun the test

To run this test again, delete the transaction that contains the offer code purchase. In Xcode, choose Debug > StoreKit > Manage Transactions. Select the transaction and click Delete.

## See Also

### Offers
- [Testing an introductory offer in Xcode](./testing-an-introductory-offer-in-xcode.md)
  Verify your app’s introductory offer eligibility checks, before and after the customer redeems the offer.
- [Testing a promotional offer in Xcode](./testing-a-promotional-offer-in-xcode.md)
  Verify your app’s promotional offer eligibility logic, and the offer the transaction reports.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-an-offer-code-in-xcode)*