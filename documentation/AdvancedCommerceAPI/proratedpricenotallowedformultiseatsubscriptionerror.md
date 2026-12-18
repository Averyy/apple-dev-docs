# ProratedPriceNotAllowedForMultiSeatSubscriptionError

**Framework**: Advanced Commerce API  
**Kind**: dictionary  
**Role**: Object

An error that indicates the request includes a prorated price for a multiseat purchase.

**Availability**:
- Advanced Commerce API 1.3+

## Declaration

```
object ProratedPriceNotAllowedForMultiSeatSubscriptionError
```

## Mentions

- [Advanced Commerce API changelog](./changelog.md)

## Discussion

A [`SubscriptionModifyInAppRequest`](./subscriptionmodifyinapprequest.md) returns this error if it includes a `proratedPrice` for a subscription that a customer buys as a multiseat purchase. The App Store prices a multiseat subscription from its `seatPriceTiers`, so omit `proratedPrice`.

## Properties

- `errorCode` (number): **Allowed Values**: `4000301`
- `errorMessage` (string): **Allowed Values**: `Invalid request. proratedPrice isn't supported for a multiseat subscription.`

## See Also

### Error codes
- [object ACAPriceIncreaseIsNotCurrentlySupportedInIndiaError](./acapriceincreaseisnotcurrentlysupportedinindiaerror.md)
- [object AddSeatsMustBeSoleChangeError](./addseatsmustbesolechangeerror.md)
  An error that indicates a request to add seats includes other changes.
- [object AddSeatsRequiresImmediateEffectiveError](./addseatsrequiresimmediateeffectiveerror.md)
  An error that indicates a request to add seats doesn’t take effect immediately.
- [object AlreadyRefundedError](./alreadyrefundederror.md)
- [object AppAppleIdRequiresAppleProductIdError](./appappleidrequiresappleproductiderror.md)
- [object AppTransactionIdNotSupportedError](./apptransactionidnotsupportederror.md)
  An error that indicates the endpoint doesn’t support an app transaction identifier.
- [object AtLeastOneItemError](./atleastoneitemerror.md)
- [object AtLeastOneOfDisplayNameOrDescriptionError](./atleastoneofdisplaynameordescriptionerror.md)
- [object BillingCycleResetWithEffectiveLaterError](./billingcycleresetwitheffectivelatererror.md)
- [object BundleItemAdditionRequiresImmediatelyError](./bundleitemadditionrequiresimmediatelyerror.md)
- [object BundleItemPreviousTransactionIdIsBundleError](./bundleitemprevioustransactionidisbundleerror.md)
- [object BundleItemRemovalRequiresNextBillCycleError](./bundleitemremovalrequiresnextbillcycleerror.md)
- [object BundleItemsOnNonBundleParentError](./bundleitemsonnonbundleparenterror.md)
- [object BundleMigrateNotSupportedError](./bundlemigratenotsupportederror.md)
- [object BundleMigrateSkuMismatchError](./bundlemigrateskumismatcherror.md)


---

*[View on Apple Developer](https://developer.apple.com/documentation/advancedcommerceapi/proratedpricenotallowedformultiseatsubscriptionerror)*