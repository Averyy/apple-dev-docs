# Change History Endpoints

**Framework**: Apple Ads Platform API  
**Role**: API Collection

Query audit summaries and retrieve change detail records for entities in an ad account.

**Availability**:
- Apple Ads Platform API 1.0+

## Overview

Change History provides a chronological log of every create, update, and delete operation performed on campaign entities within an ad account. Each entry captures what changed, which entity the change affected, who made the change, and when it occurred. Use it alongside the Reports API ([Managing Reports](./reports.md)) to correlate configuration changes with shifts in campaign performance.

> 💡 **Tip**: Each summary row’s `metas` array includes a `detailId` you can pass straight to `GET /v1/change-history/{detailId}` ([`Get Change History Detail`](./get-change-details-by-detailid.md)). See [`AuditSummary.Metas`](./auditsummary/metas-data.dictionary.md) for details.

## Review the Endpoints

Change History exposes two endpoints: one to query audit summaries and one to retrieve field-level change details.

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/v1/change-history/query` | Queries audit summaries grouped by transaction, returning one row per (`userType`, `modifiedBy`, `transactionId`, `eventType`, `entityType`) combination with a `count` of entity changes for that grouping. See [`Query Change History`](./query-audit-summary-grouped-by-transaction.md) for details. |
| `GET` | `/v1/change-history/{detailId}` | Retrieves field-level before and after values for a single entity change. See [`Get Change History Detail`](./get-change-details-by-detailid.md) for details. |

### Authenticate and Pace Requests

Both endpoints are ad account scoped, so every request requires the `X-AP-Context` header with your `adAccountId`. See [Managing Ad Accounts and API Access](./access-overview.md). Change History requests count toward your quota, so watch the rate-limit headers described in [Applying Rate Limits](./rate-limits.md).

### Structure the Request

The change history query endpoint uses a different schema from other `/query` endpoints in the API. See [`AuditQuery`](./auditquery.md) for the request body fields and [`AuditQuery.Options`](./auditquery/options-data.dictionary.md) for the `options` keys.

### Interpret the Response

See [`AuditSummary`](./auditsummary.md) for the query response rows and [`ChangeDetails`](./changedetails.md) for the detail response.

### Look Up Entity Types and Fields

The `entityType` and `field` values in change history records match the names of API entities and fields. To look up an entity, see [`Campaign`](./campaign.md), [`AdGroup`](./adgroup.md), [`Ad`](./ad.md), [`Creative`](./creative.md), [`Keyword`](./keyword.md), [`NegativeKeyword`](./negativekeyword.md), [`LocationGroup`](./locationgroup.md), [`AdAccount`](./adaccount.md), and [`Org`](./org.md).

## Topics

- [Query Change History](./query-audit-summary-grouped-by-transaction.md)
  Query audit summaries grouped by transaction across a specified time range.
- [Get Change History Detail](./get-change-details-by-detailid.md)
  Retrieve field-level before and after values for a single entity change.

## See Also

### Related Documentation
- [Managing Reports](./reports.md)
  Retrieve performance data for campaigns, ad groups, ads, keywords, and search terms.
- [Applying Rate Limits](./rate-limits.md)
  Track your remaining quota and pace requests.
- [Managing Ad Accounts and API Access](./access-overview.md)
  Authenticate your requests, scope them to an ad account, and apply role-based access levels.
### Change History
- [Change History Response Objects](./change-history-response-objects.md)
  Parse the audit summary and change detail objects returned by change history endpoints.
- [Change History Query Objects](./change-history-query-objects.md)
  Build the filter, sort, and pagination inputs for change history query requests.
- [Change History Enumerations](./change-history-enumerations.md)
  Look up the enumerated values accepted in change history query and response fields.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/change-history-endpoints)*