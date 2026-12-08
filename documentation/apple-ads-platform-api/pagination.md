# Pagination

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Pagination state in change history list responses.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object Pagination
```

## Discussion

The `Pagination` object is returned in the `pagination` field of [`BaseAuditResponse`](./baseauditresponse.md) (and its subtypes [`AuditSummaryResponse`](./auditsummaryresponse.md) and [`ChangeDetailsResponse`](./changedetailsresponse.md)).

To page through results, increment `offset` by `pageSize` on each subsequent request until `offset >= totalCount`. When `needTotals` is `"false"` in the [`AuditQuery`](./auditquery.md) options, page forward instead until the response `result` array is empty.

The detail endpoint pages differently. [`Get Change History Detail`](./get-change-details-by-detailid.md) uses `limit` and `offset` to page through the `changes` array within a single record, so this object doesn’t describe that paging.

### Example

```json
{
  "offset": 0,
  "pageSize": 50,
  "totalCount": 137
}
```

## Properties

- `offset` (integer): Zero-based index of the first record on the current page.

  **Minimum**: `0`
- `pageSize` (integer): The number of records returned on this page.

  **Minimum**: `1`
- `totalCount` (integer): The total number of records matching the query across all pages. Returns `0` when `needTotals` is set to `"false"` in the request options. Read-only.

  **Minimum**: `0`

## See Also

- [object AuditQuery](./auditquery.md)
  Request body for the Query Change History endpoint.
- [object AuditFilter](./auditfilter.md)
  A single filter condition in an audit query request.
- [object AuditSorting](./auditsorting.md)
  A sort directive in an audit query request.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/pagination)*