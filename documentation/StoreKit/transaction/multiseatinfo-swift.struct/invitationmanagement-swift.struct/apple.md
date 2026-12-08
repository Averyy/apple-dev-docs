# apple

**Framework**: StoreKit  
**Kind**: property  
**Role**: Type Property

An invitation model in which Apple hosts the invitations.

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
static let apple: Transaction.MultiSeatInfo.InvitationManagement
```

## Discussion

The group purchaser invites people by using the invitation sheet that the system presents, or in Manage Subscriptions. Each person who joins gets their own transaction, with an ownership type of [`assigned`](../../ownershiptype-swift.struct/assigned.md).

For more information, see [Supporting multiseat purchases in your app](../../../supporting-multiseat-purchases-in-your-app.md).

## See Also

### Identifying the invitation model
- [static let developer: Transaction.MultiSeatInfo.InvitationManagement](./developer.md)
  An invitation model in which you host the invitations.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/multiseatinfo-swift.struct/invitationmanagement-swift.struct/apple)*