# revocationPercentage

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The percentage, in milliunits, of the transaction that the App Store has refunded or revoked.

**Availability**:
- App Store Server Notifications 2.20+

## Declaration

```
int32 revocationPercentage
```

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)



**Maximum**: `100000`

**Minimum**: `0`

## Discussion

The revocation percentage value is rounded to three decimal places of precision, and is expressed as an integer, in milliunits. This field is present in the [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md) for  refunded transactions. This field doesn’t appear if the refund is reversed.

The following table shows several examples of revocation percentages, and their milliunit equivalents:

| Percentage | Integer equivalent, in milliunits |
| --- | --- |
| 67.932% | 67932 |
| 0.015% | 15 |
| 40% | 40000 |
| 100% | 100000 |

## See Also

### Revocations
- [type revocationDate](./revocationdate.md)
  The UNIX time, in milliseconds, that the App Store refunded the transaction or revoked it from Family Sharing.
- [type revocationReason](./revocationreason.md)
  The reason that the App Store refunded the transaction or revoked it from Family Sharing.
- [type revocationType](./revocationtype.md)
  The type of the refund or revocation that applies to the transaction.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/revocationpercentage)*