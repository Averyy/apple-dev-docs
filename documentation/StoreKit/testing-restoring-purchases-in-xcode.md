# Testing restoring purchases in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app handles a request to restore purchases when the customer has nothing to restore.

## Overview

All apps need to provide a way for customers to restore purchases, such as a Restore Purchases button. Test how your app handles that request when the customer has no purchases to restore.

There’s nothing for your app to restore explicitly. The [`currentEntitlements`](./transaction/currententitlements.md) property reports the products the customer is entitled to and emits nothing when there are none. The [`all`](./transaction/all.md) property is empty when the customer has no purchase history. The [`sync()`](./appstore/sync%28%29.md) method provides the functionality of a Restore Purchases button, and it displays a system prompt that asks the customer to authenticate with their App Store credentials. Call [`sync()`](./appstore/sync%28%29.md) only in response to an explicit action the customer takes. In regular operations, there’s no need to call [`sync()`](./appstore/sync%28%29.md).

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Include at least one non-consumable product, auto-renewable subscription, or non-renewing subscription in your StoreKit configuration file.
- Delete all the transactions, to simulate a customer with no Apple In-App Purchases. In Xcode, choose Debug > StoreKit > Manage Transactions, select all the transactions, and click Delete.
- In your app, implement a Restore Purchases button that calls [`sync()`](./appstore/sync%28%29.md).

### Test restoring purchases without existing purchases

To test restoring purchases without existing purchases, run your app in the Xcode environment and follow these steps:

1. In your code, iterate [`currentEntitlements`](./transaction/currententitlements.md) and verify that the sequence finishes without emitting a transaction.
2. In your code, verify that [`all`](./transaction/all.md) is also empty, and that [`latest(for:)`](./transaction/latest%28for%29.md) is `nil` for each product identifier your app sells.
3. Check that your app presents its unpurchased state, rather than leaving a progress indicator on screen.
4. In your app, tap Restore Purchases.
5. In your code, verify that [`sync()`](./appstore/sync%28%29.md) returns without throwing, and that [`currentEntitlements`](./transaction/currententitlements.md) still emits nothing.
6. Check that your app tells the customer there’s nothing to restore, instead of failing silently.

If your app uses SwiftUI, [`currentEntitlementTask(for:priority:action:)`](../SwiftUI/view/currententitlementtask%28for,priority,action%29.md) is the declarative equivalent of an entitlement check, and reports the same outcomes through [`EntitlementTaskState`](./entitlementtaskstate.md).

### Reset or rerun the test

You can repeat this test scenario without additional steps.

## See Also

### Purchases and transactions
- [Testing an interrupted purchase in Xcode](./testing-an-interrupted-purchase-in-xcode.md)
  Verify that your app handles a purchase that the customer completes outside your app.
- [Testing a volume purchase in Xcode](./testing-a-volume-purchase-in-xcode.md)
  Verify that your app unlocks content for a subscription that an organization assigns to a customer.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-restoring-purchases-in-xcode)*