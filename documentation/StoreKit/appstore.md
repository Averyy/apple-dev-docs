# AppStore

**Framework**: StoreKit  
**Kind**: enum  
**Role**: Enumeration

Interactions with the App Store, such as managing subscriptions, verifying devices, authorizing payments, synchronizing transactions, getting the environment, and more.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 15.0+
- visionOS 1.0+
- watchOS 8.0+

## Declaration

```swift
enum AppStore
```

## Overview

Use these static functions and variables to perform tasks like showing the manage subscriptions sheet, getting the device verification ID, determining whether users can make purchases, and more.

## Topics

### Checking the environment
- [AppStore.Environment](./appstore/environment.md)
  Constants that represent the App Store server environment.
### Checking payment setup
- [static var canMakePayments: Bool](./appstore/canmakepayments.md)
  A Boolean value that indicates whether the person can make purchases.
### Checking current age rating
- [static var ageRatingCode: Int?](./appstore/ageratingcode.md)
  The current age rating code for your app.
### Verifying devices
- [static var deviceVerificationID: UUID?](./appstore/deviceverificationid.md)
  The device verification identifier to use to verify whether signed information is valid for the current device.
### Getting the platform
- [AppStore.Platform](./appstore/platform.md)
  Values that represent Apple platforms.
### Managing subscriptions
- [static func showManageSubscriptions(in: UIWindowScene) async throws](./appstore/showmanagesubscriptions%28in%29.md)
  Presents the App Store sheet for managing subscriptions.
- [static func showManageSubscriptions(in: UIWindowScene, subscriptionGroupID: String) async throws](./appstore/showmanagesubscriptions%28in,subscriptiongroupid%29.md)
  Presents the App Store sheet for managing subscriptions for a subscription group.
- [static func showManageSubscriptions(from: NSWindow) async throws](./appstore/showmanagesubscriptions%28from%29.md)
  Presents the App Store sheet for managing subscriptions.
- [static func showManageSubscriptions(from: NSWindow, subscriptionGroupID: String) async throws](./appstore/showmanagesubscriptions%28from,subscriptiongroupid%29.md)
  Presents the App Store sheet for managing subscriptions for a subscription group.
### Requesting reviews
- [struct RequestReviewAction](./requestreviewaction.md)
  An instance that tells StoreKit to request an App Store rating or review, if appropriate.
- [static func requestReview(in: UIWindowScene)](./appstore/requestreview%28in%29-1q8qs.md)
  Tells StoreKit to request an App Store rating or review from the user, if appropriate, using the specified scene.
- [static func requestReview(in: NSViewController)](./appstore/requestreview%28in%29-4r0y9.md)
  Tells StoreKit to request an App Store rating or review from the user, if appropriate, using the specified view controller.
### Presenting the offer code redemption sheet
- [Supporting offer codes in your app](./supporting-offer-codes-in-your-app.md)
  Enable customers to redeem offer codes through the App Store or within your app.
- [static func presentOfferCodeRedeemSheet(from: UIViewController, options: Set<RedeemOption>) async throws -> VerificationResult<Transaction>](./appstore/presentoffercoderedeemsheet%28from,options%29-89agc.md)
  Presents a sheet that enables users to redeem subscription offer codes that you configure in App Store Connect.
- [func offerCodeRedemption(options: Set<RedeemOption>, isPresented: Binding<Bool>, onCompletion: (Result<VerificationResult<Transaction>, any Error>) -> Void) -> some View
](../SwiftUI/view/offercoderedemption%28options,ispresented,oncompletion%29.md)
  Presents a sheet that enables customers to redeem offer codes that you configure in App Store Connect.
### Restoring purchases
- [static func sync() async throws](./appstore/sync%28%29.md)
  Synchronizes your app’s transaction information and subscription status with information from the App Store.
### Merchandising
- [static func presentMerchandising(AppStoreMerchandisingKind, from: UIViewController) async throws -> AppStoreMerchandisingKind.PresentationResult](./appstore/presentmerchandising%28_,from%29-hkrd.md)
  Displays a sheet that merchandises your subscription bundles, using the specified view controller.
- [static func presentMerchandising(AppStoreMerchandisingKind, from: NSWindow) async throws -> AppStoreMerchandisingKind.PresentationResult](./appstore/presentmerchandising%28_,from%29-8bblo.md)
  Displays a sheet that merchandises your subscription bundles, using the specified window.
- [struct AppStoreMerchandisingKind](./appstoremerchandisingkind.md)
  A type that specifies which subscription offerings the App Store displays in a merchandising sheet.
### Deprecated
- [static func presentOfferCodeRedeemSheet(in: UIWindowScene) async throws](./appstore/presentoffercoderedeemsheet%28in%29.md)
  Displays a sheet in the window scene that enables customers to redeem an offer code that you configure in App Store Connect.
- [func offerCodeRedemption(isPresented: Binding<Bool>, onCompletion: (Result<Void, any Error>) -> Void) -> some View
](../SwiftUI/view/offercoderedemption%28ispresented,oncompletion%29.md)
- [static func presentOfferCodeRedeemSheet(from: NSViewController) async throws](./appstore/presentoffercoderedeemsheet%28from%29.md)
  Displays a sheet in the view that enables customers to redeem an offer code that you configure in App Store Connect.
### Type Methods
- [static func presentMultiSeatDataSharingConsentSheet(from: NSWindow, originalTransactionID: UInt64) async throws](./appstore/presentmultiseatdatasharingconsentsheet%28from,originaltransactionid%29-4cvx8.md)
  Presents the data sharing consent sheet from a window, where a subscriber decides whether to share account-level data with you.
- [static func presentMultiSeatDataSharingConsentSheet(from: UIViewController, originalTransactionID: UInt64) async throws](./appstore/presentmultiseatdatasharingconsentsheet%28from,originaltransactionid%29-8pwjw.md)
  Presents the data sharing consent sheet from a view controller, where a subscriber decides whether to share account-level data with you.
- [static func presentMultiSeatInvitationSheet(from: UIViewController, originalTransactionID: UInt64) async throws](./appstore/presentmultiseatinvitationsheet%28from,originaltransactionid%29-297p2.md)
  Presents the Apple-owned multi-seat invitation sheet from a view controller, so a subscriber can invite others to join their subscription.
- [static func presentMultiSeatInvitationSheet(from: NSWindow, originalTransactionID: UInt64) async throws](./appstore/presentmultiseatinvitationsheet%28from,originaltransactionid%29-6bty5.md)
  Presents the Apple-owned multi-seat invitation sheet from a window, so a subscriber can invite others to join their subscription.
- [static func presentOfferCodeRedeemSheet(from: NSWindow, options: Set<RedeemOption>) async throws -> VerificationResult<Transaction>](./appstore/presentoffercoderedeemsheet%28from,options%29-gj8m.md)
  Presents a sheet that enables users to redeem subscription offer codes that you configure in App Store Connect.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### App Store interactions
- [struct AppTransaction](./apptransaction.md)
  Information that represents the customer’s purchase of the app, cryptographically signed by the App Store.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/appstore)*