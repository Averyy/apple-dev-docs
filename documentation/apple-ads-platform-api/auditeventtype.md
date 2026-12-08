# AuditEventType

**Framework**: Apple Ads Platform API  
**Kind**: typealias  
**Role**: Type

Enumeration of change operation types in change history.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
string AuditEventType
```

## Possible Values

- `CREATE`: The system creates a new entity. `oldValues` is empty on all associated field change objects.
- `UPDATE`: The system modifies one or more fields on an existing entity. Both `oldValues` and `newValues` are populated.
- `DELETE`: The system soft-deletes the entity. Because it implements deletion as a record update, `newValues` is populated. Expect fields such as the deleted flag, modification time, and system status reasons to appear with their updated values. `oldValues` reflects the pre-deletion state of each changed field.

## Discussion

`AuditEventType` values appear in audit summary objects and change detail objects. In an [`AuditQuery`](./auditquery.md) request, use them in the `eventType` filter to narrow results to specific change operations:

```json
{
  "field": "eventType",
  "operator": "IN",
  "value": [
    "CREATE",
    "DELETE"
  ]
}
```

## See Also

- [type AuditOperator](./auditoperator.md)
  Enumeration of supported operators.
- [type AuditSortOrder](./auditsortorder.md)
  Sort direction for audit sorting entries in a change history query.
- [type AuditUserType](./auditusertype.md)
  Enumeration of actor categories in change history records.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/auditeventtype)*