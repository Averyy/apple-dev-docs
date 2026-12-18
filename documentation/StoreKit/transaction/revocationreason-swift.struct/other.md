# other

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

The value that indicates a customer canceled the transaction for other reasons.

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
static let other: Transaction.RevocationReason
```

## Discussion

Other reasons may include, for example, an accidental purchase.

## See Also

### Revocation reasons
- [static let developerIssue: Transaction.RevocationReason](./developerissue.md)
  The value that indicates a customer canceled the transaction due to an actual or perceived issue within your app.
- [static var upgradedToBundle: Transaction.RevocationReason](./upgradedtobundle.md)
  The value that indicates the App Store revoked the transaction because the customer upgraded to a subscription bundle.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/revocationreason-swift.struct/other)*