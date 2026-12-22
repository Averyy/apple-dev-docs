# AuditFilter

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

A single filter condition in an audit query request.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AuditFilter
```

## Discussion

The `AuditFilter` object narrows change history query results. Each filter names a field, a comparison operator, and one or more values to match against. The system combines multiple filters in the same request with logical AND.

Every `AuditQuery` request requires `eventTime` and `entityType` filters. For `eventTime`, use `BETWEEN` with two values for a bounded range:

```json
{
  "field": "eventTime",
  "operator": "BETWEEN",
  "value": [
    "2025-03-01",
    "2025-03-31"
  ]
}
```

Use `GREATER_THAN` or `LESS_THAN` with a single value for an open-ended range:

```json
{
  "field": "eventTime",
  "operator": "GREATER_THAN",
  "value": "2025-03-01T00:00:00.000Z"
}
```

```json
{
  "field": "eventTime",
  "operator": "LESS_THAN",
  "value": "2025-03-31T23:59:59.999Z"
}
```

Use `IN` for categorical filters:

```json
{
  "field": "entityType",
  "operator": "IN",
  "value": [
    "Campaign",
    "AdGroup"
  ]
}
```

```json
{
  "field": "eventType",
  "operator": "IN",
  "value": [
    "UPDATE"
  ]
}
```

```json
{
  "field": "userType",
  "operator": "IN",
  "value": [
    "CUSTOMER_API"
  ]
}
```

For the filterable fields, their supported operators, and accepted values, see [`Query Change History`](./query-audit-summary-grouped-by-transaction.md).

### Identify entity types

The `entityType` field in both summary and detail responses identifies which API entity the change affected. Its value matches the name of the API entity that changed, and an unsupported value returns a `400 Bad Request` error. Supported values include the following:

| Entity Type | Description |
| --- | --- |
| [`Org`](./org.md) | Organization: the top-level account holder |
| [`AdAccount`](./adaccount.md) | Ad account: scopes campaigns and billing |
| [`Campaign`](./campaign.md) | Campaign: top-level advertising structure |
| [`AdGroup`](./adgroup.md) | Ad group: targeting and bidding unit within a campaign |
| [`Keyword`](./keyword.md) | Positive keyword targeting within an ad group |
| [`NegativeKeyword`](./negativekeyword.md) | Negative keyword exclusion at campaign or ad group level |
| [`Ad`](./ad.md) | Individual ad creative within an ad group |
| [`Creative`](./creative.md) | Creative object defining pre-tap ad experience and destination |
| [`LocationGroup`](./locationgroup.md) | Location group used for geo-targeting in Apple Maps campaigns |

### Example

```json
{
  "field": "campaignId",
  "operator": "IN",
  "value": [
    "123456789",
    "987654321"
  ]
}
```

## Topics

### Dictionaries
- [object AuditFilter.Value](./auditfilter/value-data.dictionary.md)
  One or more filter values, provided as a string or array of strings.

## Properties

- `field` (string): The name of the field to filter on. See [`Query Change History`](./query-audit-summary-grouped-by-transaction.md) for the filterable fields.
- `operator` (AuditOperator): The comparison operator to apply. See [`AuditOperator`](./auditoperator.md). See [`Query Change History`](./query-audit-summary-grouped-by-transaction.md) for the operators each field supports.
- `value` (AuditFilter.Value): One or more filter values as strings. See [`AuditFilter.Value`](./auditfilter/value-data.dictionary.md). For `BETWEEN`, provide exactly two values representing the inclusive lower and upper bounds.

## See Also

- [object AuditQuery](./auditquery.md)
  Request body for the Query Change History endpoint.
- [object AuditSorting](./auditsorting.md)
  A sort directive in an audit query request.
- [object Pagination](./pagination.md)
  Pagination state in change history list responses.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/auditfilter)*