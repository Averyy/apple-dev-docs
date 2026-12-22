# LocationGroup

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

A collection of business locations associated with a brand, used to target geos in Apple Maps campaigns.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object LocationGroup
```

## Discussion

The `LocationGroup` object is a targeting unit that bundles one or more brand locations under a named group. It only scopes which locations are in play. Creatives, bids, and budget remain set on the ad group or ad itself, not per location group.

To review who changed this object and when, query [`Query Change History`](./query-audit-summary-grouped-by-transaction.md) with `entityType` set to `LocationGroup`.

### Example

```json
{
  "id": "5764607523034238976",
  "name": "AwayFinder West Coast Stores",
  "brandId": "9151314442816847872",
  "adAccountId": "293897290",
  "groupType": "DYNAMIC",
  "systemStatus": "VALID",
  "rules": [
    {
      "field": "adminArea",
      "operator": "IN",
      "value": [
        "California",
        "Oregon",
        "Washington"
      ]
    }
  ],
  "locationIds": [
    "5764607523034238001",
    "5764607523034238002",
    "5764607523034238003"
  ],
  "isAllLocationsGroup": false,
  "description": "All AwayFinder locations on the West Coast",
  "groupTotal": 3,
  "eligibility": {
    "status": "ELIGIBLE"
  },
  "creationTime": "2026-02-01T09:00:00.000",
  "modificationTime": "2026-03-25T16:00:00.000"
}
```

## Properties

- `id` (string) *(required)*: ID of the location group. Read-only.
- `name` (string) *(required)*: Display name of the location group.
- `brandId` (string): Associated brand identifier.
- `adAccountId` (string): Ad account ID that owns this location group.
- `groupType` (LocationGroupType) *(required)*: Type of location grouping. Values: `STATIC`, `DYNAMIC`. See groupType Details in [`LocationGroupCreate`](./locationgroupcreate.md).
- `systemStatus` (string): System-managed status. Values: `PENDING`, `VALID`, `INVALID`, `DELETED`. Read-only.

  **Allowed Values**: `PENDING`, `VALID`, `INVALID`, `DELETED`
- `rules` ([Rule]): Array of [`Rule`](./rule.md) objects defining membership criteria for `DYNAMIC` groups.
- `locationIds` ([string]): Array of location IDs in the group. For `STATIC` groups, this is the list you supply. For `DYNAMIC` groups, this is the system-resolved membership from evaluating `rules`. Read-only for `DYNAMIC` groups.
- `isAllLocationsGroup` (boolean): `true` for the system-created “All Locations” group for a brand. Read-only.
- `description` (string): Optional description of the location group.
- `groupTotal` (int64): Total number of locations in the group. `null` while `systemStatus` is `PENDING`, populated once it becomes `VALID`. Optional and nullable. Read-only.
- `eligibility` (Eligibility): Eligibility status for this location group. See [`Eligibility`](./eligibility.md). Read-only.
- `creationTime` (date-time): Timestamp when the group was created. Read-only.
- `modificationTime` (date-time): Timestamp of the last modification. Read-only.
- `deleted` (boolean): **Default**: `false`

## See Also

- [object Brand](./brand.md)
  A brand eligible for promotion through Apple Maps ads.
- [object BrandResponse](./brandresponse.md)
  The Get Brand by ID endpoint returns this response object.
- [object BrandQueryResponse](./brandqueryresponse.md)
  The Query Brands endpoint returns this response object.
- [object BrandRejectionReasonResponse](./brandrejectionreasonresponse.md)
  A single policy assignment with rejection reason details for a brand entity.
- [object BusinessCategory](./businesscategory.md)
  A category in the Apple Maps business taxonomy used to classify brands and locations.
- [object BusinessCategoryResponse](./businesscategoryresponse.md)
  The Get Business Category endpoint returns this response object.
- [object BusinessCategoryQueryResponse](./businesscategoryqueryresponse.md)
  The Query Business Categories endpoint returns this response object.
- [object Location](./location.md)
  The brand location object.
- [object LocationResponse](./locationresponse.md)
  The response object returned by the Get a Location endpoint.
- [object LocationGroupCreate](./locationgroupcreate.md)
  The request body object for creating a new location group.
- [object LocationGroupUpdate](./locationgroupupdate.md)
  The request body object for updating an existing location group.
- [object LocationGroupResponse](./locationgroupresponse.md)
  The response object returned by the Get Location Group endpoint.
- [object LocationGroupQueryResponse](./locationgroupqueryresponse.md)
  The response object returned by the Query Location Groups endpoint.
- [object LocationQueryResponse](./locationqueryresponse.md)
  The paginated response envelope returned by the Query Locations endpoint.
- [object Eligibility](./eligibility.md)
  Eligibility status and constraint details for a Business domain entity.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/locationgroup)*