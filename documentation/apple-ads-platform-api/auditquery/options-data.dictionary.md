# AuditQuery.Options

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

A flat key-value map of additional query controls.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object AuditQuery.Options
```

## Discussion

The `options` field has three well-known keys (`needTotals`, `timeZone`, and `metadata`), each with a fixed set of accepted string values and a default. The API accepts any other key as a plain string (labeled `Any Key` on the reference page) and passes it through without affecting the query.

All keys and values in `options` are strings: pass `needTotals` as `"true"` or `"false"`, not as a boolean, and `metadata` as `"none"`, `"latest"`, or `"snapshot"`.

## Properties

- `needTotals` (string): Skip the COUNT query when set to `false`, so `pagination.totalCount` returns `0` instead of the full result count. Accepted values: `true`, `false`. Default: `true`.

  **Default**: `true`; **Allowed Values**: `true`, `false`
- `timeZone` (string): Controls how the API interprets `eventTime` filter values. `UTC` treats values as UTC. `ORTZ` interprets values in the org’s configured timezone (the `timezone` field on [`Org`](../org.md)) and converts them to UTC server-side. Accepted values: `UTC`, `ORTZ`. Default: `UTC`.

  **Allowed Values**: `UTC`, `ORTZ`
- `metadata` (string): Controls entity metadata in the `metas` entries of each [`AuditSummary`](../auditsummary.md) row. `none` returns no metadata, `latest` joins current entity metadata, `snapshot` uses metadata captured at the time of the event. Accepted values: `none`, `latest`, `snapshot`. Default: `snapshot`.

  **Default**: `none`; **Allowed Values**: `none`, `latest`, `snapshot`
- `Any Key` (string): The API accepts any key other than `needTotals`, `timeZone`, or `metadata` as an arbitrary string value, but it has no effect on query behavior.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/auditquery/options-data.dictionary)*