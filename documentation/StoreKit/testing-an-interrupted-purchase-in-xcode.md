# Testing an interrupted purchase in Xcode

**Framework**: StoreKit  
**Role**: Article

Verify that your app handles a purchase that the customer completes outside your app.

## Overview

An interrupted purchase is a transaction that requires the customer to take an action outside your app before it can complete, such as updating a payment method or agreeing to new terms and conditions. In Xcode, you can simulate a purchase interruption and its resolution to test how your code handles this scenario end to end. You can test this scenario for all Apple In-App Purchase product types.

Enabling interrupted purchases makes every purchase attempt fail until you disable the setting, so [`purchase(options:)`](./product/purchase%28options%29.md) throws — a [`Product.PurchaseError`](./product/purchaseerror.md) or a [`StoreKitError`](./storekiterror.md) — instead of returning a [`Product.PurchaseResult`](./product/purchaseresult.md). The resolved transaction arrives later on [`updates`](./transaction/updates.md) rather than as a return value, so this scenario also tests that your app runs a transaction listener from the moment it launches, and that it doesn’t treat the thrown error as a permanent failure. In the Xcode testing environment, a purchase that returns [`Product.PurchaseResult.pending`](./product/purchaseresult/pending.md) is one that’s awaiting Ask to Buy approval; for that scenario, see [Testing Ask to Buy in Xcode](./testing-ask-to-buy-in-xcode.md).

### Set up the test

Before you start, complete the basic setup in [Testing Apple In-App Purchases with StoreKit Testing in Xcode](./testing-in-app-purchases-with-storekit-testing-in-xcode.md).

Additional setup steps for this test scenario are:

- In Xcode, select the StoreKit configuration file in the Project navigator, and choose Editor > Enable Interrupted Purchases.
- In your app, start a task that iterates [`updates`](./transaction/updates.md) as soon as your app launches.

### Test an interrupted purchase

To test an interrupted purchase, run your app in the Xcode environment and follow these steps:

1. In your app, buy an Apple In-App Purchase.
2. Observe that the system displays the payment sheet.
3. On the payment sheet, tap Confirm.
4. In your code, verify that [`purchase(options:)`](./product/purchase%28options%29.md) throws, that your app handles the error without treating the purchase as permanently failed, and that it doesn’t deliver the content yet.
5. In Xcode, choose Debug > StoreKit > Manage Transactions.
6. Select the transaction and click Resolve. The test environment resumes a successful purchase.
7. In your code, verify that [`updates`](./transaction/updates.md) delivers a transaction with the same [`productID`](./transaction/productid.md) as the interrupted purchase.
8. Check that your app delivers the content, and then calls [`finish()`](./transaction/finish%28%29.md).
9. In your code, verify that [`unfinished`](./transaction/unfinished.md) no longer contains the transaction.

### Reset or rerun the test

For non-consumable products and subscriptions, delete the transaction before you run this test again. In Xcode, choose Debug > StoreKit > Manage Transactions. Select the transaction and click Delete. For consumable Apple In-App Purchases, you can run the test again without additional steps.

To reset the test environment to its default behavior, select the StoreKit configuration file in Xcode, then choose Editor > Disable Interrupted Purchases.

## See Also

### Purchases and transactions
- [Testing a volume purchase in Xcode](./testing-a-volume-purchase-in-xcode.md)
  Verify that your app unlocks content for a subscription that an organization assigns to a customer.
- [Testing restoring purchases in Xcode](./testing-restoring-purchases-in-xcode.md)
  Verify that your app handles a request to restore purchases when the customer has nothing to restore.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/testing-an-interrupted-purchase-in-xcode)*