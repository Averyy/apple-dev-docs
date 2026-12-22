# SharedBudgetUpdate

**Framework**: Apple Ads Platform API  
**Kind**: dictionary  
**Role**: Object

Request body for updating an existing budget order.

**Availability**:
- Apple Ads Platform API 1.0+

## Declaration

```
object SharedBudgetUpdate
```

## Discussion

The `SharedBudgetUpdate` object is the partial-update request payload for modifying an existing budget order. Include only the fields you want to change. Fields you leave out of the request body stay unchanged. To extend a budget that is approaching exhaustion, increase the `value.amount`. Include `value.currency` as well.

### Example

The example below shows every updatable field for reference. In a real request, include only the fields you want to change.

```json
{
  "name": "AwayFinder Q3+Q4 2025 Budget",
  "startTime": "2025-07-01T00:00:00.000",
  "endTime": "2025-12-31T23:59:59.000",
  "value": {
    "amount": "25000.00",
    "currency": "USD"
  },
  "adAccountIds": [
    123456789
  ],
  "invoiceDetail": {
    "orderNumber": "PO-2025-Q3Q4"
  }
}
```

## Topics

### Dictionaries
- [object SharedBudgetUpdate.InvoiceDetail](./sharedbudgetupdate/invoicedetail-data.dictionary.md)
  Invoice billing contact details supplied when updating a budget order.

## Properties

- `name` (string): New display name for the budget order.

  **Minimum Length**: `1`
- `startTime` (date-time): Updated budget start date and time. Format: `yyyy-MM-dd'T'HH:mm:ss.SSS` in UTC (for example, `2026-07-01T00:00:00.000`). Must be tomorrow or later (midnight UTC). Today is rejected.
- `endTime` (date-time): Updated budget end date and time. Format: `yyyy-MM-dd'T'HH:mm:ss.SSS` in UTC. Set to `null` to remove an expiration date, making the budget open-ended.
- `value` (Money): Updated budget amount. Specify both `amount` and `currency`, even when you change only the amount. Omitting `currency` returns an error. See [`Money`](./money.md).
- `adAccountIds` ([int64]): The ad account IDs this budget order applies to. At least one ID is required. Mutable.
- `invoiceDetail` (SharedBudgetUpdate.InvoiceDetail): Updated billing contact details. See [`InvoiceDetail`](./invoicedetail.md).

## See Also

- [object SharedBudget](./sharedbudget.md)
  A budget order.
- [object SharedBudgetCreate](./sharedbudgetcreate.md)
  The request body for creating a new budget order.
- [object SharedBudgetResponse](./sharedbudgetresponse.md)
  The response object for a single budget order operation.
- [object SharedBudgetQueryResponse](./sharedbudgetqueryresponse.md)
  The response object for a budget order query.
- [object SharedBudgetAssignment](./sharedbudgetassignment.md)
  Represents a single budget order assignment within a campaign’s `sharedBudgets` array.
- [object SharedBudgetAssignmentCreate](./sharedbudgetassignmentcreate.md)
  Request payload for assigning a campaign to a budget order at campaign creation time.
- [object SharedBudgetAssignmentUpdate](./sharedbudgetassignmentupdate.md)
  Request payload for changing or removing a campaign’s budget order assignment.
- [object InvoiceDetail](./invoicedetail.md)
  Invoice billing details for accounts on the Line of Credit (LOC) payment model.
- [object InvoiceDetailUpdate](./invoicedetailupdate.md)
  The request body for updating the invoice details of a budget order.


---

*[View on Apple Developer](https://developer.apple.com/documentation/apple-ads-platform-api/sharedbudgetupdate)*