# Transaction.RevocationReason

**Framework**: StoreKit  
**Kind**: struct  
**Role**: Structure

Reasons that describe why the App Store may refund or revoke a transaction.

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
struct RevocationReason
```

## Topics

### Revocation reasons
- [static let developerIssue: Transaction.RevocationReason](./revocationreason-swift.struct/developerissue.md)
  The value that indicates a customer canceled the transaction due to an actual or perceived issue within your app.
- [static let other: Transaction.RevocationReason](./revocationreason-swift.struct/other.md)
  The value that indicates a customer canceled the transaction for other reasons.
- [static var upgradedToBundle: Transaction.RevocationReason](./revocationreason-swift.struct/upgradedtobundle.md)
  The value that indicates the App Store revoked the transaction because the customer upgraded to a subscription bundle.
### Getting a localized description
- [var localizedDescription: String](./revocationreason-swift.struct/localizeddescription.md)
  The localized text that describes the revocation reason.

## Relationships

### Conforms To
- [Equatable](../../Swift/equatable.md)
- [Hashable](../../Swift/hashable.md)
- [RawRepresentable](../../Swift/rawrepresentable.md)
- [Sendable](../../Swift/sendable.md)
- [SendableMetatype](../../Swift/sendablemetatype.md)

## See Also

### Getting revocation status
- [let revocationDate: Date?](./revocationdate.md)
  The date that the App Store refunded or revoked the transaction.
- [let revocationReason: Transaction.RevocationReason?](./revocationreason-swift.property.md)
  The reason that the App Store refunded or revoked the transaction.
- [let revocationType: Transaction.RevocationType?](./revocationtype-swift.property.md)
  The type of refund or revocation that applies to the transaction.
- [Transaction.RevocationType](./revocationtype-swift.struct.md)
  The types of refunds and revocations that apply to transactions.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/revocationreason-swift.struct)*