# Testing billing retry and the billing grace period in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app detects a subscription in a billing retry state and in a billing grace period.

## Overview

When billing for a subscription renewal fails, for example when a card expires, the App Store retries billing and attempts to recover the subscription. You can enable a billing grace period for your app in App Store Connect so that subscribers keep access to paid content while the App Store retries billing. Test these scenarios in Xcode to confirm that your app detects subscriptions in a billing retry state and in a billing grace period.

Drive the test from [`updates`](./product/subscriptioninfo/status-swift.struct/updates.md) and assert on [`state`](./product/subscriptioninfo/status-swift.struct/state.md), then cross-check the [`Product.SubscriptionInfo.RenewalInfo`](./product/subscriptioninfo/renewalinfo.md) payload for [`isInBillingRetry`](./product/subscriptioninfo/renewalinfo/isinbillingretry.md), [`gracePeriodExpirationDate`](./product/subscriptioninfo/renewalinfo/graceperiodexpirationdate.md), and [`expirationReason`](./product/subscriptioninfo/renewalinfo/expirationreason-swift.property.md).

> **Note**:  Auto-renewable subscriptions in a billing grace period are entitled to service. A subscription with a [`Product.SubscriptionInfo.RenewalState`](./product/subscriptioninfo/renewalstate.md) of [`inGracePeriod`](./product/subscriptioninfo/renewalstate/ingraceperiod.md) appears in [`currentEntitlements`](./transaction/currententitlements.md); one in the [`inBillingRetryPeriod`](./product/subscriptioninfo/renewalstate/inbillingretryperiod.md) state doesn’t appear at all. If your app gates access on [`currentEntitlements`](./transaction/currententitlements.md), that distinction is what preserves a grace-period subscriber’s access.

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Select your StoreKit configuration file in the Project navigator, and add an auto-renewable subscription to it.
- Choose Editor > Enable Billing Grace Period. This step simulates enabling the billing grace period for your app in App Store Connect. To test billing retry without a billing grace period, leave this setting disabled.
- Choose Editor > Enable Billing Retry on Renewal. This step causes all subscription renewals to go into a billing retry state.
- Choose Editor > Subscription Renewal Rate, and select a rate. For more information about the rates of time available in the testing environment, see [`timeRate`](../StoreKitTest/sktestsession/timerate-swift.property.md).
- In your app, buy the auto-renewable subscription, and start a task that iterates [`updates`](./product/subscriptioninfo/status-swift.struct/updates.md).

### Test a billing grace period

To test your app’s handling of a billing grace period, follow these steps:

1. In the testing environment, wait for the subscription period to elapse. The subscription goes into a billing retry state and a billing grace period.
2. In your code, verify that [`state`](./product/subscriptioninfo/status-swift.struct/state.md) is [`inGracePeriod`](./product/subscriptioninfo/renewalstate/ingraceperiod.md), and that the renewal information reports [`isInBillingRetry`](./product/subscriptioninfo/renewalinfo/isinbillingretry.md) as `true` with a [`gracePeriodExpirationDate`](./product/subscriptioninfo/renewalinfo/graceperiodexpirationdate.md) in the future.
3. In Xcode, choose Debug > StoreKit > Manage Transactions, and verify that the subscription transaction is in the billing grace period state.
4. Check that your app continues to provide uninterrupted access to the features the subscription provides.

### Test a billing grace period expiration

To test your app’s handling of a billing grace period expiration, follow these steps:

1. In the testing environment, wait until the billing grace period elapses for the subscription.
2. In your code, verify that [`state`](./product/subscriptioninfo/status-swift.struct/state.md) is now [`inBillingRetryPeriod`](./product/subscriptioninfo/renewalstate/inbillingretryperiod.md), and that [`gracePeriodExpirationDate`](./product/subscriptioninfo/renewalinfo/graceperiodexpirationdate.md) has passed.
3. In Xcode, choose Debug > StoreKit > Manage Transactions, and verify that the subscription transaction is in the billing retry state, and no longer in the billing grace period state.
4. Check that your app behaves consistently with a subscription expiration, and that the subscription no longer appears in [`currentEntitlements`](./transaction/currententitlements.md).
5. Wait for the billing retry period to end, and verify that [`state`](./product/subscriptioninfo/status-swift.struct/state.md) becomes [`expired`](./product/subscriptioninfo/renewalstate/expired.md) with an [`expirationReason`](./product/subscriptioninfo/renewalinfo/expirationreason-swift.property.md) of [`billingError`](./product/subscriptioninfo/renewalinfo/expirationreason-swift.struct/billingerror.md).

### Test resolving a billing issue

To test resolving a billing issue, either with a billing grace period or without one, follow these steps:

1. In the testing environment, wait for the subscription period to elapse.
2. In Xcode, choose Debug > StoreKit > Manage Transactions.
3. Find and select the subscription transaction.
4. Verify that the subscription transaction is in either the billing grace period state or the billing retry state.
5. Click the Resolve Issues button to resolve the billing issue.
6. In your code, verify that [`state`](./product/subscriptioninfo/status-swift.struct/state.md) returns to [`subscribed`](./product/subscriptioninfo/renewalstate/subscribed.md), and check that your app provides access to the subscription’s features again.

Use [`localizedDescription`](./product/subscriptioninfo/renewalstate/localizeddescription.md) when you need to show a renewal state to the customer, rather than composing the string yourself.

### Reset or rerun the test

You can repeat each of these tests by waiting for another renewal period to elapse. When you’re done, turn off the billing retry and billing grace period settings to prevent them from affecting future tests.

## See Also

### Subscriptions
- [Testing the manage subscriptions sheet in Xcode](./testing-managing-subscriptions-in-xcode.md)
  Verify that your app observes an upgrade and a cancellation that the customer makes on the App Store sheet.
- [Testing price increase consent in Xcode](./testing-price-increase-consent-in-xcode.md)
  Verify that your app displays the price increase consent sheet, and reads the resulting status.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-billing-retry-and-grace-periods-in-xcode)*