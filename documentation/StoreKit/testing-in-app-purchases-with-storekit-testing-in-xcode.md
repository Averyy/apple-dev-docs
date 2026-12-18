# Testing Apple In-App Purchases with StoreKit Testing in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify your implementation of Apple In-App Purchases against product data you configure locally and transactions that Xcode signs.

## Overview

StoreKit Testing in Xcode runs your app against the Apple In-App Purchases you define in a StoreKit configuration file in your project, so you don’t have to configure products in App Store Connect before you start testing.

To test Apple In-App Purchases in Xcode, first create a StoreKit configuration file and enable StoreKit testing in your scheme. Then choose the scenarios that match the products your app sells and the code paths you need to exercise, and run each one in the Xcode testing environment. Each scenario article lists the setup it needs, the steps to run it, and how to reset the environment to run it again.

StoreKit Testing in Xcode is convenient early in the development process. You can run your tests on a simulated or physical device without a network connection. Local testing does have limits: Xcode signs the transactions it creates, so it doesn’t exercise the App Store server or any server-to-server flows your app depends on, such as [App Store Server Notifications](../AppStoreServerNotifications/AppStoreServerNotifications.md). Test those in the sandbox environment, which uses the products you configure in App Store Connect. For more information, see [Testing at all stages of development with Xcode and the sandbox](./testing-at-all-stages-of-development-with-xcode-and-the-sandbox.md) and [Testing Apple In-App Purchases with sandbox](./testing-in-app-purchases-with-sandbox.md).

> **Note**:  You can’t sign in to a Sandbox Apple Account on a simulated device. To test a sandbox purchase, use a physical device.

### Set up StoreKit Testing in Xcode

Before you can start testing in Xcode, complete the steps in [Setting up StoreKit Testing in Xcode](../Xcode/setting-up-storekit-testing-in-xcode.md), including creating a StoreKit configuration file and enabling StoreKit testing in Xcode. The test scenarios in these articles require this basic setup.

Verifying transactions needs no additional setup. Xcode signs each transaction it creates as a JSON Web Signature (JWS) payload that StoreKit verifies on device, so there’s no certificate to save and no receipt validation to configure for the test environment.

Select the relevant test scenarios to build a test plan for your app. Not every scenario applies to every app. Each test scenario provides additional setup steps, if necessary, along with instructions about how to minimally reset the environment to repeat the test.

Most of these scenarios use the Xcode StoreKit transaction manager, which you open by choosing Debug > StoreKit > Manage Transactions while your app runs. For more information about using the transaction manager, see [Testing in-app purchases with StoreKit transaction manager in Xcode](../Xcode/testing-in-app-purchases-with-storekit-transaction-manager-in-code.md). To drive a scenario from a test suite instead of running it by hand, use [`SKTestSession`](../StoreKitTest/sktestsession.md).

> **Note**:  In visionOS, start a purchase with [`purchase(confirmIn:options:)`](./product/purchase%28confirmin,options%29-6dj6y.md) rather than [`purchase(options:)`](./product/purchase%28options%29.md), which isn’t available there. The rest of each scenario is the same.

### Verify a signed transaction

The App Store signs transaction information in JWS format, and StoreKit delivers it to your app wrapped in a [`VerificationResult`](./verificationresult.md) that StoreKit verifies on device. In the Xcode testing environment, Xcode signs the transactions with a certificate that StoreKit trusts, so verification succeeds locally exactly as it does in production, and your app takes the same code path in both environments. There’s nothing to set up and nothing to validate yourself: handle each case of [`VerificationResult`](./verificationresult.md), or read the payload with [`payloadValue`](./verificationresult/payloadvalue.md), which throws when the payload doesn’t pass verification.

Make sure that you handle [`VerificationResult.unverified(_:_:)`](./verificationresult/unverified%28_,_%29.md) transactions, even though verification succeeds in the Xcode testing environment, because your app may receive [`VerificationResult.unverified(_:_:)`](./verificationresult/unverified%28_,_%29.md) transactions in production.

In the Xcode testing environment, Xcode uses a self-signed certificate to sign transactions, and generates a new one for each device. Your server’s production validation rejects the [`jwsRepresentation`](./verificationresult/jwsrepresentation-21vgo.md) of one of these transactions, which makes the Xcode environment a useful negative test to confirm that your server refuses a transaction it shouldn’t trust. Use the sandbox environment to test the round trip to your server, and to the App Store server, which provides transactions that the App Store signs. For more information, see [Testing Apple In-App Purchases with sandbox](./testing-in-app-purchases-with-sandbox.md).

```swift
func handle(_ verificationResult: VerificationResult<Transaction>) async {
    switch verificationResult {
    case .verified(let transaction):
        // StoreKit verified the signature. Deliver the content, and then
        // finish the transaction.
        await unlockContent(for: transaction)
        await transaction.finish()
    case .unverified(let transaction, let verificationError):
        // Handle unverified transactions based on your business model.
        print("\(transaction.productID) failed verification: \(verificationError)")
    }
}
```

Additional setup steps for this test scenario are:

- Add at least one Apple In-App Purchase to your StoreKit configuration file.
- In your app, start a task that iterates [`updates`](./transaction/updates.md) as soon as your app launches.

To verify a signed transaction, run your app in the Xcode environment and follow these steps:

1. In your app, buy the Apple In-App Purchase.
2. On the payment sheet, tap Confirm.
3. In your code, verify that [`purchase(options:)`](./product/purchase%28options%29.md) returns [`Product.PurchaseResult.success(_:)`](./product/purchaseresult/success%28_%29.md) with a [`VerificationResult`](./verificationresult.md).
4. In your code, verify that the result is [`VerificationResult.verified(_:)`](./verificationresult/verified%28_%29.md), and read the transaction from it with [`payloadValue`](./verificationresult/payloadvalue.md).
5. Check that your app delivers the content, and then calls [`finish()`](./transaction/finish%28%29.md).
6. In Xcode, choose Debug > StoreKit > Manage Transactions, and verify that the transaction appears for the product you bought.

To run this test again, delete the transaction. In Xcode, choose Debug > StoreKit > Manage Transactions. Select the transaction and click Delete.

## Topics

### Offers
- [Testing an introductory offer in Xcode](./testing-an-introductory-offer-in-xcode.md)
  Verify your app’s introductory offer eligibility checks, before and after the customer redeems the offer.
- [Testing a promotional offer in Xcode](./testing-a-promotional-offer-in-xcode.md)
  Verify your app’s promotional offer eligibility logic, and the offer the transaction reports.
- [Testing an offer code in Xcode](./testing-an-offer-code-in-xcode.md)
  Verify that your app redeems an offer code and reads the resulting transaction.
### Purchases and transactions
- [Testing an interrupted purchase in Xcode](./testing-an-interrupted-purchase-in-xcode.md)
  Verify that your app handles a purchase that the customer completes outside your app.
- [Testing a volume purchase in Xcode](./testing-a-volume-purchase-in-xcode.md)
  Verify that your app unlocks content for a subscription that an organization assigns to a customer.
- [Testing restoring purchases in Xcode](./testing-restoring-purchases-in-xcode.md)
  Verify that your app handles a request to restore purchases when the customer has nothing to restore.
### Subscriptions
- [Testing the manage subscriptions sheet in Xcode](./testing-managing-subscriptions-in-xcode.md)
  Verify that your app observes an upgrade and a cancellation that the customer makes on the App Store sheet.
- [Testing billing retry and the billing grace period in Xcode](./testing-billing-retry-and-grace-periods-in-xcode.md)
  Verify that your app detects a subscription in a billing retry state and in a billing grace period.
- [Testing price increase consent in Xcode](./testing-price-increase-consent-in-xcode.md)
  Verify that your app displays the price increase consent sheet, and reads the resulting status.
### Subscription bundles and suites
- [Testing a subscription bundle or suite in Xcode](./testing-a-subscription-bundle-or-suite-in-xcode.md)
  Verify that your app identifies a locally configured subscription bundle or suite, and delivers its leaf subscription.

## See Also

### Apple In-App Purchase Testing
- [Testing at all stages of development with Xcode and the sandbox](./testing-at-all-stages-of-development-with-xcode-and-the-sandbox.md)
  Verify your implementation of Apple In-App Purchases by testing your code throughout its development.
- [Testing Apple In-App Purchases with sandbox](./testing-in-app-purchases-with-sandbox.md)
  Test your implementation of Apple In-App Purchases using real product information and server-to-server transactions in the sandbox environment.
- [Testing refund requests](./testing-refund-requests.md)
  Test your app’s implementation of refund requests, and your app’s and server’s handling of approved and declined refunds.
- [Testing win-back offers in Xcode](./testing-win-back-offers-in-xcode.md)
  Validate your app’s handling of win-back offers that you configure for the testing environment.
- [Testing Ask to Buy in Xcode](./testing-ask-to-buy-in-xcode.md)
  Validate your app’s handling of Ask To Buy in the testing environment.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-in-app-purchases-with-storekit-testing-in-xcode)*