# AuditOperator

**Framework**: Apple Ads Platform API  
**Kind**: typealias  
**Role**: Type

Enumeration of supported operators.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
string AuditOperator
```

## Possible Values

- `EQUALS`: Exact match. The field value must equal the single provided filter value.
- `IN`: Set membership. The field value must be one of the provided values. Use this for categorical fields like `entityType`, `eventType`, and `userType`.
- `LESS_THAN`: The field value must be strictly less than the provided value.
- `LESS_THAN_OR_EQUAL_TO`: The field value must be less than or equal to the provided value. The change history query endpoint doesn’t support this operator and returns a `400 Bad Request` error.
- `GREATER_THAN`: The field value must be strictly greater than the provided value.
- `GREATER_THAN_OR_EQUAL_TO`: The field value must be greater than or equal to the provided value. The change history query endpoint doesn’t support this operator and returns a `400 Bad Request` error.
- `BETWEEN`: The field value must fall within the inclusive range defined by exactly two values. Use it for a bounded `eventTime` range.

## Discussion

Use these comparison operators in the `operator` field of an [`AuditFilter`](./auditfilter.md) in a change history query.

## Discussion

The `AuditOperator` determines how the system applies the filter `values` against the target field. Use `GREATER_THAN` or `LESS_THAN` with a single timestamp for an open-ended `eventTime` filter.

Every valid `AuditQuery` must include an `entityType` filter and at least one filter on `eventTime` using `BETWEEN`, `GREATER_THAN`, or `LESS_THAN`. All other filters use `EQUALS` or `IN`.

The endpoint that accepts an `AuditFilter` is [`Query Change History`](./query-audit-summary-grouped-by-transaction.md).

## See Also

- [type AuditEventType](./auditeventtype.md)
  Enumeration of change operation types in change history.
- [type AuditSortOrder](./auditsortorder.md)
  Sort direction for audit sorting entries in a change history query.
- [type AuditUserType](./auditusertype.md)
  Enumeration of actor categories in change history records.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/auditoperator)*