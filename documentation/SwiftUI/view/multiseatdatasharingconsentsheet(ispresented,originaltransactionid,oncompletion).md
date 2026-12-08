# multiSeatDataSharingConsentSheet(isPresented:originalTransactionID:onCompletion:)

**Framework**: SwiftUI  
**Kind**: method  
**Role**: Instance Method

Presents the data sharing consent sheet, where a subscriber decides whether to share account-level data with you.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+

## Declaration

```swift
@MainActor
@preconcurrency func multiSeatDataSharingConsentSheet(isPresented: Binding<Bool>, originalTransactionID: UInt64, onCompletion: @escaping @MainActor (Result<Void, any Error>) -> Void = { _ in }) -> some View
```

## Discussion

Use this modifier to ask a subscriber whether to share account-level data with you as part of a membership in a multi-seat subscription. The App Store records the subscriber’s decision and doesn’t return it to your app. The system presents the sheet when `isPresented` changes to `true`. The system draws the sheet out of process, so setting `isPresented` to `false` doesn’t dismiss a sheet that’s already presented. Only the subscriber can dismiss the sheet.

To display the sheet using UIKit or AppKit, see `AppStore/presentMultiSeatDataSharingConsentSheet(from:originalTransactionID:)`.

## Parameters

- `isPresented`: A binding to a Boolean value that determines whether the system displays the sheet. You set the Boolean value to `true` to cause the system to display the sheet. The system sets it to `false` when the subscriber dismisses the sheet or the sheet fails to present.
- `originalTransactionID`: The original transaction identifier of the multi-seat subscription for which consent is being requested.
- `onCompletion`: A closure the system calls with the result of the presentation. The closure receives a success result when the subscriber dismisses the sheet, whatever choice the subscriber makes. On failure, it receives the error that prevented the system from presenting the sheet: `StoreKitError/unsupported` if the user isn’t signed in to the App Store, or if the subscriber isn’t eligible or eligibility hasn’t been checked using `Product/SubscriptionInfo/multiSeatDataSharingConsentEligibility(originalTransactionID:)` since the sheet was last presented, or another error if the system can’t present the sheet.

## See Also

### Interacting with the App Store and Apple Music
- [func appStoreOverlay(isPresented: Binding<Bool>, configuration: () -> SKOverlay.Configuration) -> some View](./appstoreoverlay%28ispresented,configuration%29.md)
  Presents a StoreKit overlay when a given condition is true.
- [func manageSubscriptionsSheet(isPresented: Binding<Bool>) -> some View](./managesubscriptionssheet%28ispresented%29.md)
  Presents the App Store sheet for managing subscriptions.
- [func refundRequestSheet(for: Transaction.ID, isPresented: Binding<Bool>, onDismiss: ((Result<Transaction.RefundRequestStatus, Transaction.RefundRequestError>) -> ())?) -> some View](./refundrequestsheet%28for,ispresented,ondismiss%29.md)
  Display the refund request sheet for the given transaction.
- [func offerCodeRedemption(options: Set<RedeemOption>, isPresented: Binding<Bool>, onCompletion: (Result<VerificationResult<Transaction>, any Error>) -> Void) -> some View](./offercoderedemption%28options,ispresented,oncompletion%29.md)
  Presents a sheet that enables customers to redeem offer codes that you configure in App Store Connect.
- [func musicPicker(isPresented:title:selection:)](./musicpicker%28ispresented,title,selection%29.md)
  Presents a music picker to select items from the Apple Music catalog and the user’s music library.
- [func musicSubscriptionOffer(isPresented: Binding<Bool>, options: MusicSubscriptionOffer.Options, onLoadCompletion: ((any Error)?) -> Void) -> some View](./musicsubscriptionoffer%28ispresented,options,onloadcompletion%29.md)
  Initiates the process of presenting a sheet with subscription offers for Apple Music when the `isPresented` binding is `true`.
- [func currentEntitlementTask(for: String, priority: TaskPriority, action: (EntitlementTaskState<VerificationResult<Transaction>?>) async -> ()) -> some View](./currententitlementtask%28for,priority,action%29.md)
  Declares the view as dependent on the entitlement of an In-App Purchase product, and returns a modified view.
- [func inAppPurchaseOptions(((Product) async -> Set<Product.PurchaseOption>)?) -> some View](./inapppurchaseoptions%28_%29.md)
  Add a function to call before initiating a purchase from StoreKit view within this view, providing a set of options for the purchase.
- [func manageSubscriptionsSheet(isPresented: Binding<Bool>, subscriptionGroupID: String) -> some View](./managesubscriptionssheet%28ispresented,subscriptiongroupid%29.md)
  Presents the App Store sheet for managing subscriptions for a subscription group.
- [func multiSeatInvitationBehavior(MultiSeatInvitationBehavior) -> some View](./multiseatinvitationbehavior%28_%29.md)
  Sets the behavior of the Apple-owned invitation sheet that appears after a customer purchases a multi-seat subscription from a StoreKit view.
- [func multiSeatInvitationSheet(isPresented: Binding<Bool>, originalTransactionID: UInt64, onCompletion: (Result<Void, any Error>) -> Void) -> some View](./multiseatinvitationsheet%28ispresented,originaltransactionid,oncompletion%29.md)
  Presents the Apple-owned multi-seat invitation sheet, allowing the subscriber to invite others to join their multi-seat subscription.
- [func onInAppPurchaseCompletion(perform: ((Product, Result<Product.PurchaseResult, any Error>) async -> ())?) -> some View](./oninapppurchasecompletion%28perform%29.md)
  Add an action to perform when a purchase initiated from a StoreKit view within this view completes.
- [func onInAppPurchaseStart(perform: ((Product) async -> ())?) -> some View](./oninapppurchasestart%28perform%29.md)
  Add an action to perform when a user triggers the purchase button on a StoreKit view within this view.
- [func productIconBorder() -> some View](./producticonborder%28%29.md)
  Adds a standard border to an in-app purchase product’s icon .
- [func productViewStyle(some ProductViewStyle) -> some View](./productviewstyle%28_%29.md)
  Sets the style for In-App Purchase product views within a view.


---

*[View on Apple Developer](https://developer.apple.com/documentation/swiftui/view/multiseatdatasharingconsentsheet(ispresented:originaltransactionid:oncompletion:))*