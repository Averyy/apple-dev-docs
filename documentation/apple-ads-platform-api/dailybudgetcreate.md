# DailyBudgetCreate

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Request wrapper for setting a campaign’s daily budget at creation time.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object DailyBudgetCreate
```

## Discussion

The `DailyBudgetCreate` object is the create-time counterpart to [`DailyBudget`](./dailybudget.md). It wraps a single `value` field containing the desired daily spend cap as a `Money` object. The `dailyBudget` field is required for all campaigns. The `sharedBudgets` field may also be provided to assign the campaign to one or more budget orders.

### Example

```json
{
  "value": {
    "amount": "100.00",
    "currency": "USD"
  }
}
```

## Properties

- `value` (Money): The daily budget amount as a Money object with `amount` (decimal string) and ISO 4217 `currency` code. Both are required, and omitting `currency` returns an error. See [`Money`](./money.md).

## See Also

- [object Campaign](./campaign.md)
  The top-level container that defines a campaign’s promoted object, billing, scheduling, and targeting.
- [object CampaignCreate](./campaigncreate.md)
  The request body for creating a new campaign.
- [object CampaignUpdate](./campaignupdate.md)
  The request body for updating an existing Campaign object.
- [object CampaignResponse](./campaignresponse.md)
  The response object for a Campaign operation.
- [object CampaignQueryResponse](./campaignqueryresponse.md)
  The response object for a Campaign query, containing matched results and pagination metadata.
- [object CampaignTargeting](./campaigntargeting.md)
  Defines where a campaign is eligible to serve ads, including supply source, placement, and geographic markets.
- [object CampaignTargetingCreate](./campaigntargetingcreate.md)
  Targeting configuration supplied when creating a campaign.
- [object DailyBudget](./dailybudget.md)
  Daily budget cap for a campaign.
- [object Money](./money.md)
  Monetary representation with currency.
- [object InvoiceDetailCreate](./invoicedetailcreate.md)
  Invoice billing contact details supplied when creating a campaign or budget order.
- [object LegacyAppLimitedStatusReasonDetailsResponse](./legacyapplimitedstatusreasondetailsresponse.md)
  Response wrapper returning per-country or per-region limited-status reasons for legacy app campaigns.
- [object CampaignTargetingUpdate](./campaigntargetingupdate.md)
  Targeting configuration for updating an existing campaign’s supply source, placement, and geographic markets.
- [object DailyBudgetUpdate](./dailybudgetupdate.md)
  Request wrapper for updating a campaign’s daily budget amount.
- [object LegacyAppLimitedStatusReasonDetails](./legacyapplimitedstatusreasondetails.md)
  Per-country or per-region limited-status reasons for legacy app campaigns.
- [object ResponsePagination](./responsepagination.md)
  Pagination metadata returned in Campaign list responses, supporting offset-based navigation.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/dailybudgetcreate)*