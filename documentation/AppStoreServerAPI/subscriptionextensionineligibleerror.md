# SubscriptionExtensionIneligibleError

**Framework**: App Store Server API  
**Kind**: dictionary  
**Role**: Object

An error that indicates the subscription doesn’t qualify for a renewal-date extension due to its subscription state.

**Availability**:
- App Store Server API 1.1+

## Declaration

```
object SubscriptionExtensionIneligibleError
```

## Discussion

This error applies to the [`Extend a Subscription Renewal Date`](./extend-a-subscription-renewal-date.md) endpoint.

Auto-renewable subscriptions in the following states aren’t eligible for renewal date extensions:

- Subscriptions in a free offer period
- Inactive subscriptions in a billing retry state
- Subscriptions in a grace period state with an expiration date in the past
- Subscriptions that have already received two renewal date extensions within the past 365 days
- Subscriptions waiting for the customer to consent to a price increase
- Expired subscriptions

## Properties

- `errorCode` (int64): **Allowed Values**: `4030004`
- `errorMessage` (string): **Allowed Values**: `Forbidden - subscription state ineligible for extension.`

## See Also

### Errors
- [object AccountNotFoundError](./accountnotfounderror.md)
  An error that indicates the App Store account wasn’t found.
- [object AdvancedCommerceTransactionNotSupportedError](./advancedcommercetransactionnotsupportederror.md)
  An error that indicates Advanced Commerce API transactions are not supported by the endpoint.
- [object AppNotFoundError](./appnotfounderror.md)
  An error that indicates the app wasn’t found.
- [object AppTransactionDoesNotExistError](./apptransactiondoesnotexisterror.md)
  An error response that indicates an app transaction doesn’t exist for the specified customer.
- [object AppTransactionIdNotSupportedError](./apptransactionidnotsupportederror.md)
  An error that indicates the endpoint doesn’t support an app transaction ID.
- [object AssignedSubscriptionExtensionIneligibleError](./assignedsubscriptionextensionineligibleerror.md)
  An error that indicates a subscription isn’t eligible for a renewal date extension because the customer has access through an organization or group.
- [object FamilySharedSubscriptionExtensionIneligibleError](./familysharedsubscriptionextensionineligibleerror.md)
  An error that indicates a subscription isn’t directly eligible for a renewal date extension because the customer obtained it through Family Sharing.
- [object FamilyTransactionNotSupportedError](./familytransactionnotsupportederror.md)
  An error that indicates the transaction is for a product the customer obtains through Family Sharing, which the endpoint doesn’t support.
- [object GeneralInternalError](./generalinternalerror.md)
  An error that indicates a general internal error.
- [object GeneralBadRequestError](./generalbadrequesterror.md)
  An error that indicates an invalid request.
- [object InvalidAppAccountTokenUUIDError](./invalidappaccounttokenuuiderror.md)
  An error that indicates the app account token value is not a valid UUID.
- [object InvalidAppIdentifierError](./invalidappidentifiererror.md)
  An error that indicates an invalid app identifier.
- [object InvalidAssignedTransactionNotSupportedError](./invalidassignedtransactionnotsupportederror.md)
  An error that indicates the transaction is one that an organization or group assigns to the customer, which the endpoint doesn’t support.
- [object InvalidEmptyStorefrontCountryCodeListError](./invalidemptystorefrontcountrycodelisterror.md)
  An error that indicates a required storefront country code is empty.
- [object InvalidExtendByDaysError](./invalidextendbydayserror.md)
  An error that indicates an invalid extend-by-days value.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreserverapi/subscriptionextensionineligibleerror)*