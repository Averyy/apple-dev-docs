# bundleProductId

**Framework**: App Store Server Notifications  
**Kind**: typealias  
**Role**: Type

The product identifier of the bundle that includes this product.

**Availability**:
- App Store Server Notifications 2.26+

## Declaration

```
string bundleProductId
```

## Mentions

- [App Store Server Notifications changelog](./app-store-server-notifications-changelog.md)

## Discussion

A subscription bundle purchase creates a transaction for each product the bundle includes, not for the bundle product. [`productId`](./productid.md) is your product’s identifier, and this field is the product identifier of the bundle that includes it.

For a subscription suite, this field is the product identifier of the suite the customer purchased. A suite is the only product the customer can purchase, and one suite purchase produces a transaction in every participating app, each carrying that app’s own service-only [`productId`](./productid.md) and the same suite identifier in this field.

This field is omitted when the customer purchases the product on its own, outside a bundle.

Compare the value in [`JWSTransactionDecodedPayload`](./jwstransactiondecodedpayload.md) with the value in [`JWSRenewalInfoDecodedPayload`](./jwsrenewalinfodecodedpayload.md) to detect a pending change of bundle tier. A customer’s move to a higher tier takes effect immediately, so both payloads report the new bundle. A move to a lower tier takes effect at the next renewal date, and while that change is pending, the transaction reports the bundle the customer has now and the renewal information reports the bundle the subscription renews into. The App Store sends a `DID_CHANGE_RENEWAL_PREF` notification with the `DOWNGRADE` [`subtype`](./subtype.md) for that scheduled change, and one with no subtype if the customer returns to their current bundle before it takes effect.

The same comparison detects a pending change of suite. A suite plan change is always a move between two suites in the same suite subscription group, so it occurs only when that group holds more than one suite.

> **Note**:  Read this field when your server is checking whether a bundle or a suite is the source of a customer’s entitlement to your content. But entitle the customer with [`productId`](./productid.md), which is the same whether the customer purchases the product on its own or as part of a bundle. For a product in a suite, [`productId`](./productid.md) is the service-only product that turns on service in your app, and it’s still the value to entitle on.

## See Also

### Bundles and suites
- [type bundleSubscriptionGroupIdentifier](./bundlesubscriptiongroupidentifier.md)
  The subscription group identifier of the bundle that includes this product.
- [type willUnbundle](./willunbundle.md)
  A Boolean value that indicates whether the subscription leaves the bundle at the next renewal and renews as a standalone subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/appstoreservernotifications/bundleproductid)*