# expirationIntent

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The reason an auto-renewable subscription expired.

**Availability**:
- App Store Server Notifications 2.0+

## Declaration

```
int32 expirationIntent
```

## Possible Values

- `1`: The customer canceled their subscription.
- `2`: Billing error; for example, the customer’s payment information is no longer valid.
- `3`: The customer didn’t consent to an auto-renewable subscription price increase that requires their consent, or to a subscription offer conversion that requires their consent, so the subscription expired. For more information about subscription price increases that require customer consent, see [Auto-renewable subscription price increase thresholds](https://developer.apple.com/help/app-store-connect/reference/auto-renewable-subscription-price-increase-thresholds). For more information about offer conversions that require customer consent, see [Consent for subscription offer conversions](https://developer.apple.com/help/app-store-connect/reference/consent-for-subscription-offer-conversions).
- `4`: The product wasn’t available for purchase at the time of renewal.
- `5`: The subscription expired for some other reason.
- `6`: The customer left the subscription bundle that includes this product, and the subscription renews as a standalone subscription.

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

When a customer chooses to leave a bundle, the App Store sets an expiration intent of `6` on the bundle subscription. The bundle expires at the renewal date, and your product’s subscription renews as a standalone subscription from that date, at its standalone price, so the customer keeps access to your content. The App Store sends an `EXPIRED` notification with the `BUNDLE_PLAN_CHANGE` subtype for that expiration, and a `SUBSCRIBED` notification with the same subtype for the standalone subscription that begins.

An expiration intent of `1` means the customer canceled and the subscription doesn’t renew. An expiration intent of `6` means the customer left the bundle and the subscription continues as a standalone subscription, so treat it as a continuing subscription rather than a lapse.

To see the change before the bundle expires, check [`willUnbundle`](./willunbundle.md) in the [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md). That value is `true` while the subscription is set to leave the bundle at the next renewal date, and `false` in the renewal information that reports this expiration intent, because the bundle subscription is no longer active. The standalone subscription that begins at the renewal date reports the bundle subscription’s original transaction identifier in [`previousOriginalTransactionId`](./previousoriginaltransactionid.md).

An expiration intent of `6` applies to subscription bundles only. A subscription suite has no standalone counterpart for the subscription to fall back to, so a suite expiration never reports this value.

## See Also

### Subscription renewal and expiration
- [type autoRenewStatus](./autorenewstatus.md)
  The renewal status for an auto-renewable subscription.
- [type autoRenewProductId](./autorenewproductid.md)
  The identifier of the product that renews at the next billing period.
- [type billingPlanType](./billingplantype.md)
- [type expiresDate](./expiresdate.md)
  The UNIX time, in milliseconds, an auto-renewable subscription purchase expires or renews.
- [type isUpgraded](./isupgraded.md)
  A Boolean value that indicates whether the customer upgraded to another subscription.
- [type renewalBillingPlanType](./renewalbillingplantype.md)
- [type renewalDate](./renewaldate.md)
  The UNIX time, in milliseconds, when the most recent auto-renewable subscription purchase expires.
- [type renewalPrice](./renewalprice.md)
  The renewal price, in milliunits, of the auto-renewable subscription that renews at the next billing period.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/expirationintent)*