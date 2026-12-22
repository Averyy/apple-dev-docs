# Query Assets

**Framework**: Apple Ads Platform API  
**Kind**: httpRequest  
**Role**: Web Service Endpoint

Retrieve a paginated list of creative assets using filters and sorting.

**Availability**:
- Apple Ads Platform API 1.0+

## Discussion

This endpoint queries assets using a standard `QueryRequest` body. Filter by `promotedObjectId` to retrieve all assets for a specific brand. An empty request body returns all assets with default pagination. Without `sorting`, results are sorted by `modificationTime`, descending, unlike the ID, descending default on other query endpoints.

After uploading an asset, use this endpoint to check `eligibility` status in bulk rather than polling each asset individually.

See [`QueryFilterOperator`](./queryfilteroperator.md) for the full set of supported comparison operators.

### Filterable Fields

| Field | Type | Operators | Sortable | Description |
| --- | --- | --- | --- | --- |
| `id` | string (UUID) | `EQUALS`, `NOT_EQUALS`, `IN`, `LIKE`, `STARTS_WITH` | Yes | Internal asset identifier. |
| `name` | string | `EQUALS`, `NOT_EQUALS`, `IN`, `LIKE`, `STARTS_WITH`, `ENDS_WITH` | Yes | User-facing asset name or description. |
| `assetType` | string (enum) | `EQUALS`, `NOT_EQUALS`, `IN` | Yes | The media type of the asset. See [`AssetType`](./assettype.md). |
| `providerAssetId` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | Asset identifier assigned by the provider system. |
| `promotedObjectId` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | Identifier of the promoted object. Scope to a specific brand or app. |
| `promotedObjectType` | string (enum) | `EQUALS`, `NOT_EQUALS`, `IN` | No | The type of the promoted object: `BUSINESS_BRAND` or `APPSTORE_APP`. |
| `deleted` | boolean | `EQUALS`, `NOT_EQUALS`, `IN` | No | Whether the asset has been deleted. Excluded by default unless explicitly filtered. |
| `parentAssetId` | string (UUID) | `EQUALS`, `IS_NULL`, `IS_NOT_NULL` | No | Identifier of the parent asset for a variant crop. `null` for original assets. |
| `creationTime` | string (date-time) | `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO`, `BETWEEN` | Yes | Timestamp when the asset was created. |
| `modificationTime` | string (date-time) | `EQUALS`, `NOT_EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO`, `BETWEEN` | Yes | Timestamp of the last modification to the asset. |
| `assetDetails.checkSum` | string | `EQUALS`, `IN` | No | Checksum of the asset file. |
| `assetDetails.format` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | File format of the asset, for example `PNG`. |
| `assetDetails.height` | integer | `EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO` | No | Height of the asset in pixels. |
| `assetDetails.width` | integer | `EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO` | No | Width of the asset in pixels. |
| `assetDetails.orientation` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | Orientation of the asset, for example `PORTRAIT`. |
| `assetDetails.sizeBytes` | integer | `EQUALS`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL_TO`, `LESS_THAN`, `LESS_THAN_OR_EQUAL_TO` | No | Size of the asset file in bytes. |
| `providerAssetMetadata.appPreviewDevice` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | Device type the asset is for. For example `ipadPro`. |
| `providerAssetMetadata.assetGenId` | string | `EQUALS`, `NOT_EQUALS`, `IN` | No | Provider-generated asset group identifier. |

Filter on the nested fields above using their dotted paths. The parent objects `providerAssetMetadata`, `assetDetails`, and `eligibility`, the field `eligibility.status`, and other nested fields aren’t filterable.

The request body is a [`QueryRequest`](./queryrequest.md) composed of [`QueryFilter`](./queryfilter.md) conditions and [`QuerySort`](./querysort.md) directives ([`QuerySortOrder`](./querysortorder.md)), controlled by [`QueryPagination`](./querypagination.md).

## Request Body

See [`QueryRequest`](./queryrequest.md).

Querying assets carries a couple of caveats around scope and variants:

| Constraint | Detail |
| --- | --- |
| Always filter by `promotedObjectId` | Omitting this returns assets across all brands, which may be a large result set. |
| Asset crops not included in query results | Variant assets (crops) are omitted from query responses. To retrieve a specific variant, use Get Asset by ID. |

## Payload Examples

**Query by Brand**:

Retrieve all assets for a specific brand.

### Request

```http
POST /v1/assets/query

{
 "filters": [
   {
     "field": "promotedObjectId",
     "operator": "EQUALS",
     "value": "9151314442816847872"
   },
   {
     "field": "promotedObjectType",
     "operator": "EQUALS",
     "value": "BUSINESS_BRAND"
   }
 ],
 "pagination": {
   "offset": 0,
   "pageSize": 20,
   "fetchTotalCount": true
 }
}
```

### Response

The `assetDetails` object omits `previewImageUrl` because the API returns it only for some assets. See [`AssetImage`](./assetimage.md).

```json
{
 "result": [
   {
     "id": "770e8400-e29b-41d4-a716-446655440002",
     "name": "awayfinder_hero.png",
     "assetType": "IMAGE",
     "providerAssetId": "abc123-provider-id",
     "promotedObjectId": "9151314442816847872",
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
     "creationTime": "2026-01-10T08:00:00.000",
     "modificationTime": "2026-01-10T08:00:00.000",
     "eligibility": {
       "status": "ELIGIBLE",
       "blockedGroups": [],
       "allowedGroups": []
     }
   }
 ],
 "pagination": {
   "totalCount": 1,
   "offset": 0,
   "pageSize": 20
 }
}
```

**Query App Ads Assets**:

Retrieve assets for a specific App Store app by its Adam ID.

### Request

```http
POST /v1/assets/query

{
 "filters": [
   {
     "field": "promotedObjectId",
     "operator": "EQUALS",
     "value": "123456789"
   },
   {
     "field": "promotedObjectType",
     "operator": "EQUALS",
     "value": "APPSTORE_APP"
   }
 ],
 "pagination": {
   "offset": 0,
   "pageSize": 20,
   "fetchTotalCount": true
 }
}
```

### Response

The `assetDetails` object omits `previewImageUrl` because the API returns it only for some assets. See [`AssetImage`](./assetimage.md).

```json
{
 "result": [
   {
     "id": "990e8400-e29b-41d4-a716-446655440004",
     "name": "AwayFinder Screenshot 1",
     "assetType": "IMAGE",
     "providerAssetId": "987654321-screenshot-1",
     "promotedObjectId": "123456789",
     "promotedObjectType": "APPSTORE_APP",
     "providerAssetMetadata": {
       "appPreviewDevice": "iphone_6_7",
       "assetGenId": "123456789;en-US;iphone_6_7;1;abc123def"
     },
     "assetDetails": {
       "width": 1284,
       "height": 2778,
       "format": "PNG",
       "sizeBytes": 2456789,
       "orientation": "PORTRAIT"
     },
     "parentAssetId": null,
     "variantIds": [],
     "creationTime": "2026-03-01T08:00:00.000",
     "modificationTime": "2026-03-01T08:00:00.000",
     "eligibility": {
       "status": "ELIGIBLE",
       "blockedGroups": [],
       "allowedGroups": []
     }
   }
 ],
 "pagination": {
   "totalCount": 1,
   "offset": 0,
   "pageSize": 20
 }
}
```

## Endpoint

`POST https://api.ads.apple.com/v1/assets/query`

## Parameters

### Header Parameters

- `X-AP-Context` (string) *(required)*

## Request Body

**Content-Type**: `application/json`  
**Type**: `QueryRequest`

## Responses

- `200` OK (`AssetQueryResponse`, `application/json`)
- `400` Bad Request (`AssetQueryResponse`, `application/json`)
- `401` Unauthorized (`Error`, `application/json`)
- `403` Forbidden (`Error`, `application/json`)
- `404` Not Found (`ErrorResponse`, `application/json`)
- `429` Too Many Requests (`Error`, `application/json`)
- `500` Internal Server Error (`Error`, `application/json`)

## See Also

- [Upload Asset](./upload-asset.md)
  Upload a binary image file to create a new asset.
- [Get Asset](./get-asset-by-id.md)
  Retrieve a single asset by its UUID.
- [Delete Asset](./delete-asset-by-id.md)
  Soft-delete an asset by its UUID.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/query-assets)*