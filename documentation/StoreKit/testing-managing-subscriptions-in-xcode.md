# Testing the manage subscriptions sheet in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app observes an upgrade and a cancellation that the customer makes on the App Store sheet.

## Overview

Your app can present an App Store sheet that customers use to manage their subscriptions. Present it with [`showManageSubscriptions(in:)`](./appstore/showmanagesubscriptions%28in%29.md), or with [`showManageSubscriptions(in:subscriptionGroupID:)`](./appstore/showmanagesubscriptions%28in,subscriptiongroupid%29.md) to scope the sheet to a single subscription group. Both are available in iOS, iPadOS, Mac Catalyst, and visionOS.

Verify the outcome from subscription status, rather than from what appears on screen. Observe [`updates`](./product/subscriptioninfo/status-swift.struct/updates.md) and check [`state`](./product/subscriptioninfo/status-swift.struct/state.md), which is a [`Product.SubscriptionInfo.RenewalState`](./product/subscriptioninfo/renewalstate.md), across the upgrade and the cancellation. [`renewalInfo`](./product/subscriptioninfo/status-swift.struct/renewalinfo.md) is itself a [`VerificationResult`](./verificationresult.md), so read it with [`payloadValue`](./verificationresult/payloadvalue.md).

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Include two auto-renewable subscriptions that belong to the same subscription group in your StoreKit configuration file.
- In your app, subscribe to the subscription with the lowest level of service in that subscription group.
- In your app, implement a Manage Subscriptions button that calls [`showManageSubscriptions(in:)`](./appstore/showmanagesubscriptions%28in%29.md), or that uses [`manageSubscriptionsSheet(isPresented:)`](../SwiftUI/view/managesubscriptionssheet%28ispresented%29.md) if your app uses SwiftUI.
- In your app, start a task that iterates [`updates`](./product/subscriptioninfo/status-swift.struct/updates.md) as soon as your app launches.

### Test presenting the App Store sheet for managing subscriptions

To test presenting the App Store sheet for managing subscriptions, run your app in the Xcode environment and follow these steps:

1. In your app, tap Manage Subscriptions.
2. Observe that the system displays the App Store sheet for managing subscriptions.
3. In your code, verify that [`state`](./product/subscriptioninfo/status-swift.struct/state.md) is [`subscribed`](./product/subscriptioninfo/renewalstate/subscribed.md) for the lower level of service.
4. On the sheet, upgrade to the subscription with the higher level of service in that group.
5. In your code, verify that [`updates`](./product/subscriptioninfo/status-swift.struct/updates.md) delivers a status for the higher level of service, and that [`autoRenewPreference`](./product/subscriptioninfo/renewalinfo/autorenewpreference.md) names that subscription.
6. On the sheet, cancel the subscription and confirm it in the Confirm Cancellation dialog.
7. In your code, verify that [`willAutoRenew`](./product/subscriptioninfo/renewalinfo/willautorenew.md) is `false`.
8. In Xcode, select the StoreKit configuration file in the Project navigator, and then choose Editor > Subscription Renewal Rate > Monthly Renewal Every 30 Seconds.
9. Wait for the subscription to expire, and verify that [`state`](./product/subscriptioninfo/status-swift.struct/state.md) becomes [`expired`](./product/subscriptioninfo/renewalstate/expired.md).
10. Check that your app removes access to the subscription’s features when the subscription expires.

If your app uses SwiftUI, [`subscriptionStatusTask(for:priority:action:)`](../SwiftUI/view/subscriptionstatustask%28for,priority,action%29.md) observes the same status changes declaratively.

### Reset or rerun the test

To run this test again, choose Editor > Subscription Renewal Rate > Monthly Renewal Every 30 Minutes to reset the renewal rate, and subscribe to the lower level of service again. Delete the subscription transactions first: in Xcode, choose Debug > StoreKit > Manage Transactions, select the transactions, and click Delete.

## See Also

### Subscriptions
- [Testing billing retry and the billing grace period in Xcode](./testing-billing-retry-and-grace-periods-in-xcode.md)
  Verify that your app detects a subscription in a billing retry state and in a billing grace period.
- [Testing price increase consent in Xcode](./testing-price-increase-consent-in-xcode.md)
  Verify that your app displays the price increase consent sheet, and reads the resulting status.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-managing-subscriptions-in-xcode)*