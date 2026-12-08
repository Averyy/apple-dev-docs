# developer

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

An invitation model in which you host the invitations.

**Availability**:
- iOS 27.3+
- iPadOS 27.3+
- Mac Catalyst 27.3+
- macOS 27.3+
- tvOS 27.3+
- visionOS 27.3+
- watchOS 27.3+

## Declaration

```swift
static let developer: Transaction.MultiSeatInfo.InvitationManagement
```

## Discussion

You control the invitation experience and manage who has access to the service in your app. Group members don’t get their own transactions. To manage the subscription’s seats, use the seat endpoints of the [App Store Server API](../../../../AppStoreServerAPI/AppStoreServerAPI.md).

For more information, see [Hosting group invitations in your app](../../../hosting-group-invitations-in-your-app.md).

## See Also

### Identifying the invitation model
- [static let apple: Transaction.MultiSeatInfo.InvitationManagement](./apple.md)
  An invitation model in which Apple hosts the invitations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/multiseatinfo-swift.struct/invitationmanagement-swift.struct/developer)*