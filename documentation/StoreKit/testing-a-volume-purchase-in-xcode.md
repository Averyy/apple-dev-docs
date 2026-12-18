# Testing a volume purchase in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app unlocks content for a subscription that an organization assigns to a customer.

## Overview

An organization can buy auto-renewable subscriptions in volume and assign them to the people in the organization. The customer doesn’t buy the subscription in the App Store, so the transaction reports that an organization provided it. Test this scenario in Xcode to confirm that your app unlocks the subscription’s content for an assigned transaction.

Read [`ownershipType`](./transaction/ownershiptype-swift.property.md), which is [`assigned`](./transaction/ownershiptype-swift.struct/assigned.md) for a volume purchase instead of [`purchased`](./transaction/ownershiptype-swift.struct/purchased.md). Everything else about the transaction is the same: it arrives in a [`VerificationResult`](./verificationresult.md), it appears in [`currentEntitlements`](./transaction/currententitlements.md) while the subscription is active, and the transaction needs [`finish()`](./transaction/finish%28%29.md) like any other. The [`assigned`](./transaction/ownershiptype-swift.struct/assigned.md) property is available on older operating systems, so you can read it at the same minimum as the rest of [`Transaction`](./transaction.md).

> ❗ **Important**:  An app that gates access on [`purchased`](./transaction/ownershiptype-swift.struct/purchased.md) denies service to every customer whose subscription an organization assigns to them. Gate access on [`currentEntitlements`](./transaction/currententitlements.md), which treats an assigned subscription like any other entitlement, and read [`ownershipType`](./transaction/ownershiptype-swift.property.md) only when you need to describe how the customer got the subscription.

Don’t use [`storeType`](./apptransaction/storetype-swift.property.md) to detect a volume purchase. It reports the store the app itself came from — [`consumer`](./apptransaction/storetype-swift.struct/consumer.md), [`education`](./apptransaction/storetype-swift.struct/education.md), or [`enterprise`](./apptransaction/storetype-swift.struct/enterprise.md) — so it describes the app rather than a single transaction. It also requires iOS 27 or later, and the corresponding releases on other Apple platforms. A customer can receive an assigned subscription in an app they installed from the App Store themselves.

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- Add an auto-renewable subscription to your StoreKit configuration file.
- In your app, start a task that iterates [`updates`](./transaction/updates.md) as soon as your app launches.

### Test a volume purchase

To test a volume purchase, run your app in the Xcode environment and follow these steps:

1. In Xcode, choose Debug > StoreKit > Manage Transactions.
2. At the bottom of the transaction list, click the Add button (+).
3. In the Select a Product sheet, select your auto-renewable subscription, leave Purchase (Default) selected, and click Next.
4. In the Configure a Purchase sheet, choose Volume Purchase from the Type menu.
5. Optionally, set the Purchase Date and choose a Renewal Option — Automatically Renew or Don’t Renew — and then click Done.
6. In your code, verify that [`updates`](./transaction/updates.md) delivers the transaction, and that its [`ownershipType`](./transaction/ownershiptype-swift.property.md) is [`assigned`](./transaction/ownershiptype-swift.struct/assigned.md).
7. Check that your app unlocks the subscription’s content, and then calls [`finish()`](./transaction/finish%28%29.md).
8. In your code, iterate [`currentEntitlements`](./transaction/currententitlements.md) and verify that the assigned subscription appears there.

### Reset or rerun the test

To run this test again, delete the transaction. In Xcode, choose Debug > StoreKit > Manage Transactions. Select the transaction and click Delete.

## See Also

### Purchases and transactions
- [Testing an interrupted purchase in Xcode](./testing-an-interrupted-purchase-in-xcode.md)
  Verify that your app handles a purchase that the customer completes outside your app.
- [Testing restoring purchases in Xcode](./testing-restoring-purchases-in-xcode.md)
  Verify that your app handles a request to restore purchases when the customer has nothing to restore.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-a-volume-purchase-in-xcode)*