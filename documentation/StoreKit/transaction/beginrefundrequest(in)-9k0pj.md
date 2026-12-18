# beginRefundRequest(in:)

**Framework**: StoreKit  
**Kind**: method  
**Role**: Instance Method

Presents the refund request sheet for the transaction in a window scene.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- visionOS 1.0+

## Declaration

```swift
func beginRefundRequest(in scene: UIWindowScene) async throws -> Transaction.RefundRequestStatus
```

## Mentions

- [Managing the life cycle of multiseat subscriptions](../managing-the-life-cycle-of-multiseat-subscriptions.md)
- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Testing multiseat subscriptions](../testing-multiseat-subscriptions.md)
- [Testing refund requests](../testing-refund-requests.md)

## Return Value

[`Transaction.RefundRequestStatus`](./refundrequeststatus.md)

## Discussion

Call this function from account settings or a help menu to enable customers to request a refund for an Apple In-App Purchase within your app. When you call this function, the system displays a refund sheet with the customer’s purchase details and a list of reason codes for the customer to choose from. For design guidance, see [Human Interface Guidelines > Apple In-App Purchase > Providing help with Apple In-App Purchases](https://developer.apple.com/design/human-interface-guidelines/in-app-purchase/overview/introduction/#providing-help-with-in-app-purchases).

When a customer requests a refund for consumable Apple In-App Purchases through your app, the App Stores sends a `CONSUMPTION_REQUEST` [`notificationType`](../../AppStoreServerNotifications/notificationtype.md) to your server. If the customer provided consent, respond by sending consumption data to the App Store using the [`Send Consumption Information`](../../AppStoreServerAPI/send-consumption-information.md) endpoint. If not, don’t respond to the `CONSUMPTION_REQUEST` notification.

The App Store takes up to 48 hours to either approve or deny a refund.

Refund requests in your app aren’t available for multiseat subscriptions. Direct the group purchaser to request a refund on the web instead; for more information, see [Request a refund for apps or content that you bought from Apple](https://support.apple.com/118223).

For information about setting up your server to receive notifications, see [Enabling App Store Server Notifications](../enabling-app-store-server-notifications.md).

> **Note**:  If your app uses SwiftUI, use [`refundRequestSheet(for:isPresented:onDismiss:)`](../../SwiftUI/view/refundrequestsheet%28for,ispresented,ondismiss%29.md) instead. For example usage, see [Food Truck: Building a SwiftUI multiplatform app](../../SwiftUI/food-truck-building-a-swiftui-multiplatform-app.md).

### Request a refund for a subscription bundle or suite

Refund requests support subscription bundles and subscription suites, in both the sandbox environment and production.

A customer refunds the bundle or the suite itself. There’s no way to refund one of the individual subscriptions it contains while leaving the rest of the purchase in place, because the customer paid for the bundle or suite as a single product. Passing a transaction for a subscription the customer gets through a bundle or a suite starts a refund request for that bundle or suite purchase.

For more information on bundles and suites, see [Merchandising subscription bundles in your app](../merchandising-bundles.md) and [Merchandising subscription suites in your app](../merchandising-suites.md).

### Test refund requests

The sandbox environment and StoreKit Testing in Xcode both support testing refund requests. For more information, see [Testing refund requests](../testing-refund-requests.md).

## Parameters

- `scene`: The [`UIWindowScene`](../../UIKit/uiwindowscene.md) that the system displays the sheet on.

## See Also

### Requesting refunds
- [Testing refund requests](../testing-refund-requests.md)
  Test your app’s implementation of refund requests, and your app’s and server’s handling of approved and declined refunds.
- [func beginRefundRequest(in: NSViewController) async throws -> Transaction.RefundRequestStatus](./beginrefundrequest%28in%29-63bvd.md)
  Presents the refund request sheet for the transaction in a view controller.
- [static func beginRefundRequest(for: UInt64, in: UIWindowScene) async throws -> Transaction.RefundRequestStatus](./beginrefundrequest%28for,in%29-65tph.md)
  Presents the refund request sheet for the specified transaction in a window scene.
- [static func beginRefundRequest(for: UInt64, in: NSViewController) async throws -> Transaction.RefundRequestStatus](./beginrefundrequest%28for,in%29-9mscy.md)
  Presents the refund request sheet for the specified transaction in a view controller.
- [Transaction.RefundRequestError](./refundrequesterror.md)
  The error codes for refund requests.
- [Transaction.RefundRequestStatus](./refundrequeststatus.md)
  The status codes for refund requests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/beginrefundrequest(in:)-9k0pj)*