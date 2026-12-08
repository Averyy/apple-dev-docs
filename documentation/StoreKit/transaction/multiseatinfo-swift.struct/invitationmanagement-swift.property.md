# invitationManagement

**Framework**: StoreKit  
**Kind**: property  
**Role**: Instance Property

The invitation model of the multiseat subscription, either Apple-hosted or developer-hosted invitations.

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
let invitationManagement: Transaction.MultiSeatInfo.InvitationManagement?
```

## Mentions

- [Supporting multiseat purchases in your app](../../supporting-multiseat-purchases-in-your-app.md)
- [Hosting group invitations in your app](../../hosting-group-invitations-in-your-app.md)

## Discussion

The value reflects the invitation model in effect when the subscription began. If you change how your app hosts invitations in App Store Connect, the change applies to new purchases and resubscriptions, and this value doesn’t change for existing subscriptions.

## See Also

### Getting the invitation model
- [Transaction.MultiSeatInfo.InvitationManagement](./invitationmanagement-swift.struct.md)
  Values that indicate whether Apple or you host the invitations for a multiseat subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/transaction/multiseatinfo-swift.struct/invitationmanagement-swift.property)*