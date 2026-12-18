# Testing price increase consent in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app displays the price increase consent sheet, and reads the resulting status.

## Overview

When you increase the price of an auto-renewable subscription by an amount that requires customer consent, the App Store gives the customer an opportunity to consent by presenting a sheet in your app. Your app can defer presenting that sheet to prevent it from appearing at an inconvenient time. Customers can also consent to a price increase outside your app. Test these scenarios in Xcode to verify that your app handles both deferring and displaying the sheet.

Read the state of a pending increase from [`priceIncreaseStatus`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.property.md), which reports [`Product.SubscriptionInfo.RenewalInfo.PriceIncreaseStatus.noIncreasePending`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.enum/noincreasepending.md), [`Product.SubscriptionInfo.RenewalInfo.PriceIncreaseStatus.pending`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.enum/pending.md), or [`Product.SubscriptionInfo.RenewalInfo.PriceIncreaseStatus.agreed`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.enum/agreed.md). If the customer doesn’t consent, the subscription expires at the end of the billing cycle with an [`expirationReason`](./product/subscriptioninfo/renewalinfo/expirationreason-swift.property.md) of [`didNotConsentToPriceIncrease`](./product/subscriptioninfo/renewalinfo/expirationreason-swift.struct/didnotconsenttopriceincrease.md). For more information, see [Managing Price Increases for Auto-Renewable Subscriptions](./managing-price-increases-for-auto-renewable-subscriptions.md).

The App Store presents the consent sheet as a [`Message`](./message.md), and StoreKit displays messages by default. Your app takes over the timing by iterating [`messages`](./message/messages-swift.type.property.md), matching [`priceIncreaseConsent`](./message/reason-swift.struct/priceincreaseconsent.md), and calling [`display(in:)`](./message/display%28in%29.md) when your interface is ready for it. If your app uses SwiftUI, use the [`displayStoreKitMessage`](../SwiftUI/environmentvalues/displaystorekitmessage.md) environment action, a [`DisplayMessageAction`](./displaymessageaction.md). Deferring the sheet means holding the message and displaying it later.

> ❗ **Important**:  [`Message`](./message.md) and the rest of the StoreKit message API are available in iOS, iPadOS, Mac Catalyst, and visionOS only. In macOS, tvOS, and watchOS, your app reads [`priceIncreaseStatus`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.property.md) to learn about a pending price increase, and the App Store informs the customer outside your app.

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Add an auto-renewable subscription to your StoreKit configuration file.
- In your app, buy the subscription.
- In your app, iterate [`messages`](./message/messages-swift.type.property.md) and hold any message whose [`reason`](./message/reason-swift.property.md) is [`priceIncreaseConsent`](./message/reason-swift.struct/priceincreaseconsent.md) until your interface is ready to display it.
- Optionally, increase the price of the subscription in your StoreKit configuration file. You can test this scenario without increasing the price.

### Test a deferred price increase consent sheet

To test a deferred price increase consent sheet, run your app in the Xcode environment and follow these steps:

1. In your app, navigate to a place where your app defers presenting the price increase consent sheet.
2. In Xcode, choose Debug > StoreKit > Manage Transactions.
3. Find and select the subscription transaction, and click Request Price Increase Consent.
4. In your code, verify that [`messages`](./message/messages-swift.type.property.md) delivers a message with a [`reason`](./message/reason-swift.property.md) of [`priceIncreaseConsent`](./message/reason-swift.struct/priceincreaseconsent.md), and that [`priceIncreaseStatus`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.property.md) is [`Product.SubscriptionInfo.RenewalInfo.PriceIncreaseStatus.pending`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.enum/pending.md).
5. Verify that the price increase consent sheet doesn’t appear, because your app hasn’t called [`display(in:)`](./message/display%28in%29.md) yet.
6. In your app, navigate away from the view where you defer presentation, so that your app calls [`display(in:)`](./message/display%28in%29.md).
7. Verify that the price increase consent sheet appears.
8. On the sheet, select Agree to New Price to test a customer consenting, or select Close to test a customer declining.
9. In your code, verify that [`priceIncreaseStatus`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.property.md) becomes [`Product.SubscriptionInfo.RenewalInfo.PriceIncreaseStatus.agreed`](./product/subscriptioninfo/renewalinfo/priceincreasestatus-swift.enum/agreed.md) when the customer consents.

### Test presenting the sheet without deferring it

To test presenting the sheet without deferring it, run your app in the Xcode environment and follow these steps:

1. In your app, navigate to a place where your app calls [`display(in:)`](./message/display%28in%29.md) as soon as it receives the message.
2. In Xcode, choose Debug > StoreKit > Manage Transactions.
3. Find and select the subscription transaction, and click Request Price Increase Consent.
4. Verify that the price increase consent sheet appears in your app.
5. On the sheet, select Agree to New Price to test a customer consenting, or select Close to test a customer declining.

For information about testing price increase consent in an automated test suite, see [`requestPriceIncreaseConsentForTransaction(identifier:)`](../StoreKitTest/sktestsession/requestpriceincreaseconsentfortransaction%28identifier%29.md), [`consentToPriceIncreaseForTransaction(identifier:)`](../StoreKitTest/sktestsession/consenttopriceincreasefortransaction%28identifier%29.md), and [`declinePriceIncreaseForTransaction(identifier:)`](../StoreKitTest/sktestsession/declinepriceincreasefortransaction%28identifier%29.md).

### Reset or rerun the test

To run this test again, click Request Price Increase Consent in the transaction manager again.

## See Also

### Subscriptions
- [Testing the manage subscriptions sheet in Xcode](./testing-managing-subscriptions-in-xcode.md)
  Verify that your app observes an upgrade and a cancellation that the customer makes on the App Store sheet.
- [Testing billing retry and the billing grace period in Xcode](./testing-billing-retry-and-grace-periods-in-xcode.md)
  Verify that your app detects a subscription in a billing retry state and in a billing grace period.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-price-increase-consent-in-xcode)*