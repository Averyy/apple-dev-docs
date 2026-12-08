# AuditQuery

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Request body for the Query Change History endpoint.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AuditQuery
```

## Discussion

The `AuditQuery` object is the request payload for `POST /v1/change-history/query` ([`Query Change History`](./query-audit-summary-grouped-by-transaction.md)). Every valid request must include `eventTime` and `entityType` filters. All other fields are optional and default to reasonable values when omitted.

### Required Filters

Every request requires an `eventTime` filter:

```json
{
  "field": "eventTime",
  "operator": "BETWEEN",
  "value": [
    "2025-01-01",
    "2025-01-31"
  ]
}
```

And an `entityType` filter:

```json
{
  "field": "entityType",
  "operator": "IN",
  "value": [
    "Campaign"
  ]
}
```

### Combine filters

The API combines multiple `filters` entries with logical AND. For example, to retrieve only `Campaign` `UPDATE` events in a time window:

```json
{
  "filters": [
    {
      "field": "eventTime",
      "operator": "BETWEEN",
      "value": [
        "2025-03-01",
        "2025-03-31"
      ]
    },
    {
      "field": "entityType",
      "operator": "IN",
      "value": [
        "Campaign"
      ]
    },
    {
      "field": "eventType",
      "operator": "IN",
      "value": [
        "UPDATE"
      ]
    }
  ]
}
```

To retrieve changes to the ad groups, keywords, and negative keywords within a specific campaign:

```json
{
  "filters": [
    {
      "field": "eventTime",
      "operator": "BETWEEN",
      "value": [
        "2025-03-01",
        "2025-03-31"
      ]
    },
    {
      "field": "entityType",
      "operator": "IN",
      "value": [
        "AdGroup",
        "Keyword",
        "NegativeKeyword"
      ]
    },
    {
      "field": "campaignId",
      "operator": "EQUALS",
      "value": "789012"
    }
  ]
}
```

To retrieve keyword changes made by a specific user across multiple ad groups:

```json
{
  "filters": [
    {
      "field": "eventTime",
      "operator": "BETWEEN",
      "value": [
        "2025-03-01",
        "2025-03-31"
      ]
    },
    {
      "field": "entityType",
      "operator": "IN",
      "value": [
        "Keyword"
      ]
    },
    {
      "field": "adGroupId",
      "operator": "IN",
      "value": [
        "345678",
        "345679"
      ]
    },
    {
      "field": "userId",
      "operator": "EQUALS",
      "value": "12345678"
    }
  ]
}
```

### Handle time zones

When `timeZone` is `"ORTZ"`, the server converts the `eventTime` filter values from the org’s configured timezone (the `timezone` field on [`Org`](./org.md)) to UTC before executing the query. The `eventTime` values returned in the response are always in UTC regardless of this setting.

### Performance Tips

- Set `needTotals` to `"false"` on high-volume queries where you don’t need an accurate total count. Skipping the COUNT query can substantially reduce response latency.
- Apply `entityType` and `eventType` filters to limit result set size before paginating.

### Example

A minimal valid request looks like this:

```json
{
  "filters": [
    {
      "field": "eventTime",
      "operator": "BETWEEN",
      "value": [
        "2025-03-01",
        "2025-03-31"
      ]
    },
    {
      "field": "entityType",
      "operator": "IN",
      "value": [
        "Campaign"
      ]
    }
  ],
  "pagination": {
    "offset": 0,
    "pageSize": 50
  }
}
```

## Topics

### Dictionaries
- [object AuditQuery.Options](./auditquery/options-data.dictionary.md)
  A flat key-value map of additional query controls.

## Properties

- `filters` ([AuditFilter]): An array of [`AuditFilter`](./auditfilter.md) conditions applied to the audit log. Every request requires `eventTime` and `entityType` filters, and requests that omit either return a `400 Bad Request` error. See [`Query Change History`](./query-audit-summary-grouped-by-transaction.md) for the filterable fields.
- `sorting` ([AuditSorting]): An array of sort directives. Each entry is an [`AuditSorting`](./auditsorting.md) object specifying a `field` name and an `order` of `ASC` or `DESC`. When you omit this array, the API sorts results by `eventTime` descending.
- `pagination` (Pagination): Controls the page offset and page size for the response. See [`Pagination`](./pagination.md). Uses `offset` (zero-based row index) and `pageSize` (maximum rows per page, must be ≥ 1, defaults to `1000` when you omit `pagination`).
- `options` (AuditQuery.Options): A flat key-value map of additional query controls. See [`AuditQuery.Options`](./auditquery/options-data.dictionary.md).

## See Also

- [object AuditFilter](./auditfilter.md)
  A single filter condition in an audit query request.
- [object AuditSorting](./auditsorting.md)
  A sort directive in an audit query request.
- [object Pagination](./pagination.md)
  Pagination state in change history list responses.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/auditquery)*