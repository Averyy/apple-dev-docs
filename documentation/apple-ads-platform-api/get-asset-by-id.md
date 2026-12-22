# Get Asset

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Retrieve a single asset by its UUID.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint retrieves a single asset by its UUID. Use it after uploading an asset to check its `eligibility` status before referencing it in a creative.

This endpoint still returns deleted assets, with `deleted: true`. Responses always include the `eligibility` field unless excluded via a `fields` projection parameter.

## Payload Examples

### Request

Retrieves a single asset by its UUID.

```
GET /v1/assets/770e8400-e29b-41d4-a716-446655440002
```

### Response

The `assetDetails` object omits `previewImageUrl` because the API returns it only for some assets. See [`AssetImage`](./assetimage.md).

```json
{
 "result": {
   "id": "770e8400-e29b-41d4-a716-446655440002",
   "name": "awayfinder_hero.png",
   "assetType": "IMAGE",
   "providerAssetId": "abc123-provider-id",
   "promotedObjectId": "987654321",
   "promotedObjectType": "BUSINESS_BRAND",
   "providerAssetMetadata": {},
   "assetDetails": {
     "width": 1920,
     "height": 1080,
     "format": "PNG",
     "sizeBytes": 2097152,
     "orientation": "LANDSCAPE"
   },
   "parentAssetId": null,
   "variantIds": [],
   "creationTime": "2026-03-01T12:00:00.000",
   "modificationTime": "2026-03-01T12:00:00.000",
   "eligibility": {
     "status": "ELIGIBLE",
     "blockedGroups": [],
     "allowedGroups": []
   }
 }
}
```

## Endpoint

`GET https://api.ads.apple.com/v1/assets/{id}`

## Parameters

### Path Parameters

- `id` (uuid) *(required)*

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Responses

- `200` OK (`AssetResponse`, `application/json`)
- `400` Bad Request (`Error`, `application/json`)
- `401` Unauthorized (`Error`, `application/json`)
- `403` Forbidden (`Error`, `application/json`)
- `404` Not Found (`AssetResponse`, `application/json`)
- `429` Too Many Requests (`Error`, `application/json`)
- `500` Internal Server Error (`Error`, `application/json`)

## See Also

- [Upload Asset](./upload-asset.md)
  Upload a binary image file to create a new asset.
- [Query Assets](./query-assets.md)
  Retrieve a paginated list of creative assets using filters and sorting.
- [Delete Asset](./delete-asset-by-id.md)
  Soft-delete an asset by its UUID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/get-asset-by-id)*