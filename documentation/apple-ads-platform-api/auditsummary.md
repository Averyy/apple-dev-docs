# AuditSummary

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

One row in the query change history response, grouping a single actor’s entity changes in one transaction by entity type and event type.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AuditSummary
```

## Overview

The query endpoint returns one `AuditSummary` row per unique (`userType`, `modifiedBy`, `transactionId`, `eventType`, `entityType`) combination. The `count` field reports how many entity changes of that type, user, and transaction grouping the row includes. To fetch field-level data for those changes, see [`AuditSummary.Metas`](./auditsummary/metas-data.dictionary.md).

### Example

```json
{
  "transactionId": "998877665",
  "eventType": "UPDATE",
  "eventTime": "2025-03-15T14:30:00.000Z",
  "entityType": "AdGroup",
  "count": 3,
  "metas": [],
  "userType": "CUSTOMER",
  "modifiedBy": "111222333"
}
```

## Discussion

### Use `count` to decide fetch strategy

Each row’s `count` tells you how many entity changes it covers, and each one has its own record on the detail endpoint ([`Get Change History Detail`](./get-change-details-by-detailid.md)). To get the `detailId` for each, see [`AuditSummary.Metas`](./auditsummary/metas-data.dictionary.md).

## Topics

### Dictionaries
- [object AuditSummary.Metas](./auditsummary/metas-data.dictionary.md)
  An array of per-entity entries, each with the `detailId` for that entity’s change.

## Properties

- `transactionId` (string): The unique identifier for the transaction. Matches `txnId` in the query filters.
- `eventType` (AuditEventType): The type of change operation performed in this transaction. See [`AuditEventType`](./auditeventtype.md) for possible values.
- `eventTime` (date-time): The UTC timestamp of when the change occurred, in ISO 8601 format (for example, `"2025-03-15T14:30:00.000Z"`).
- `entityType` (string): The API entity type that changed, matching the name of the API entity in the Apple Ads Platform API (for example, `Campaign`, `AdGroup`, `Keyword`). See [`AuditFilter`](./auditfilter.md) for the entity types this endpoint reports on.
- `count` (integer): The number of entity changes of this entity type, user, and transaction grouping. Use it to gauge how many detail lookups (one per `entityId`) you need from the detail endpoint.
- `metas` ([AuditSummary.Metas]): An array of per-entity metadata entries, including each entity’s `detailId`. See [`AuditSummary.Metas`](./auditsummary/metas-data.dictionary.md).
- `userType` (AuditUserType): The category of actor that made the change. See [`AuditUserType`](./auditusertype.md) for possible values. Possible values: `CUSTOMER`, `CUSTOMER_API`, `APPLE_SUPPORT`.
- `modifiedBy` (string): The identifier of the user or service that performed the change. We don’t expose user email, only `modifiedBy`.

## See Also

- [object ActivityDetail](./activitydetail.md)
  A group of field-level changes that occurred within a single activity context.
- [object AuditSummaryResponse](./auditsummaryresponse.md)
  The response envelope returned by the Query Change History endpoint, wrapping an array of audit summary rows with pagination metadata.
- [object BaseAuditResponse](./baseauditresponse.md)
  Common response envelope fields shared by all change history response objects.
- [object ChangeDetails](./changedetails.md)
  Field-level change record for a single API entity within a transaction.
- [object ChangeDetailsResponse](./changedetailsresponse.md)
  The response envelope returned by the Get Change History Detail endpoint, wrapping an array of change detail records with pagination metadata.
- [object ErrorMessage](./errormessage.md)
  Error information returned in a change history response when a request fails.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/auditsummary)*