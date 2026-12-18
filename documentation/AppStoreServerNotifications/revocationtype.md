# revocationType

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The type of the refund or revocation that applies to the transaction.

**Availability**:
- App Store Server Notifications 2.20+

## Declaration

```
string revocationType
```

## Possible Values

- `REFUND_FULL`: The transaction has a full refund.
- `REFUND_PRORATED`: The transaction has a prorated refund.
- `FAMILY_REVOKE`: The transaction is revoked from Family Sharing.
- `ASSIGNMENT_REVOKE`: The organization or group purchaser removed the transaction from the customer, the customer left the group, or a refund removed their seat.

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

If the `revocationType` is `REFUND_PRORATED`, see the [`revocationPercentage`](./revocationpercentage.md) for the prorated percentage.

A `revocationType` of `ASSIGNMENT_REVOKE` indicates that the customer no longer has access through an organization or group. Revoke the customer’s access to the content the transaction provides.

## See Also

### Revocations
- [type revocationDate](./revocationdate.md)
  The UNIX time, in milliseconds, that the App Store refunded the transaction or revoked it from Family Sharing.
- [type revocationPercentage](./revocationpercentage.md)
  The percentage, in milliunits, of the transaction that the App Store has refunded or revoked.
- [type revocationReason](./revocationreason.md)
  The reason that the App Store refunded the transaction or revoked it from Family Sharing.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/revocationtype)*