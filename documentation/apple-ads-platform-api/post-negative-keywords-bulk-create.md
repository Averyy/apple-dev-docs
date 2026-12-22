# Bulk Create Negative Keywords

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Create multiple negative keywords in a single request.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint creates multiple negative keywords in a single API call. The request body contains an `items` array where each item must contain a `correlationId` and a `BulkNegativeKeywordCreate` object. An item without `correlationId` rejects the whole request with a 400 error. You can mix campaign-level and ad-group-level negatives in the same request. The API processes each item independently.

When `allowPartialSuccess: true` is set in the request, this endpoint uses partial success semantics: if some items in the request fail validation (for example, a duplicate text and matchType combination), the API still creates the successful items. When omitted or `false`, any single item failure rejects the entire batch. The response includes a per-item result array with each item’s `correlationId`, success status, the created object, and any error details for failures.

## Payload Examples

### Request

Create two negative keywords in one request: one campaign-level and one ad-group-level. Each item in `items` maps to a result in the response by `correlationId`.

```http
POST /v1/negative-keywords/bulk-create

{
 "items": [
   {
     "correlationId": 0,
     "data": {
       "campaignId": 444555666,
       "text": "free app",
       "matchType": "BROAD",
       "status": "ENABLED"
     }
   },
   {
     "correlationId": 1,
     "data": {
       "campaignId": 444555666,
       "adGroupId": 555666777,
       "text": "cheap downloads",
       "matchType": "EXACT",
       "status": "ENABLED"
     }
   }
 ]
}
```

### Response

```json
{
 "result": [
   {
     "correlationId": 0,
     "operation": "CREATE",
     "success": true,
     "result": {
       "id": 777888999,
       "adAccountId": 123456789,
       "campaignId": 444555666,
       "text": "free app",
       "matchType": "BROAD",
       "status": "ENABLED",
       "deleted": false,
       "creationTime": "2025-01-10T08:00:00.000",
       "modificationTime": "2025-01-10T08:00:00.000"
     }
   },
   {
     "correlationId": 1,
     "operation": "CREATE",
     "success": true,
     "result": {
       "id": 777888998,
       "adAccountId": 123456789,
       "campaignId": 444555666,
       "adGroupId": 555666777,
       "text": "cheap downloads",
       "matchType": "EXACT",
       "status": "ENABLED",
       "deleted": false,
       "creationTime": "2025-01-10T08:00:00.000",
       "modificationTime": "2025-01-10T08:00:00.000"
     }
   }
 ]
}
```

## Endpoint

`POST https://api.ads.apple.com/v1/negative-keywords/bulk-create`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `NegativeKeywordCreateBulkRequest`

## Responses

- `200` OK (`NegativeKeywordCreateBulkResponse`, `application/json`)
- `400` Bad Request (`ErrorResponse`, `application/json`)
- `401` Unauthorized (`ErrorResponse`, `application/json`)
- `403` Forbidden (`ErrorResponse`, `application/json`)
- `404` Not Found (`ErrorResponse`, `application/json`)
- `429` Too Many Requests (`ErrorResponse`, `application/json`)
- `500` Internal Server Error (`ErrorResponse`, `application/json`)

## See Also

### Negative Keywords
- [Bulk Update Negative Keywords](./post-negative-keywords-bulk-update.md)
  Update multiple negative keywords in a single request.
- [Bulk Delete Negative Keywords](./post-negative-keywords-bulk-delete.md)
  Soft-deletes multiple negative keywords in a single request.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/post-negative-keywords-bulk-create)*