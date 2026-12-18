# upgradedToBundle

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

The value that indicates the App Store revoked the transaction because the customer upgraded to a subscription bundle.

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
@backDeployed(before: iOS 27.0, macOS 27.0, tvOS 27.0, watchOS 27.0, visionOS 27.0)
static var upgradedToBundle: Transaction.RevocationReason { get }
```

## Mentions

- [Merchandising subscription bundles in your app](../../merchandising-bundles.md)
- [Testing a subscription bundle or suite in Xcode](../../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Discussion

When a customer who already subscribes to your auto-renewable subscription upgrades into a subscription bundle that contains it, the App Store refunds and revokes the transaction for the standalone purchase, and sets this revocation reason on that transaction.

The customer didn’t churn and didn’t request a refund. A new transaction for the same [`productID`](../productid.md) — one that carries [`bundleProductID`](../bundleproductid.md) — replaces the revoked transaction, and the customer’s access continues without interruption.

> ❗ **Important**:  Gate access on [`currentEntitlements`](../currententitlements.md), which emits the current transaction for your app’s subscription — the bundle one. Don’t treat this revocation as churn. An app that drops a customer’s access whenever it receives a transaction that has a [`revocationDate`](../revocationdate.md) from [`updates`](../updates.md) cuts off a customer who just upgraded.

On your server, the equivalent signals are a `revocationReason` of `2` on the refunded transaction, and a `REFUND` notification with the `BUNDLE_PLAN_CHANGE` subtype. For more information about handling an upgrade into a bundle, see [Merchandising subscription bundles in your app](../../merchandising-bundles.md).

## See Also

### Revocation reasons
- [static let developerIssue: Transaction.RevocationReason](./developerissue.md)
  The value that indicates a customer canceled the transaction due to an actual or perceived issue within your app.
- [static let other: Transaction.RevocationReason](./other.md)
  The value that indicates a customer canceled the transaction for other reasons.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/revocationreason-swift.struct/upgradedtobundle)*