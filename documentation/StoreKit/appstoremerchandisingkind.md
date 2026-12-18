# AppStoreMerchandisingKind

**Framework**: StoreKit  
**Kind**: struct  
**Role**: Structure

A type that specifies which subscription offerings the App Store displays in a merchandising sheet.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.2+
- tvOS 26.0+

## Declaration

```swift
struct AppStoreMerchandisingKind
```

## Overview

The App Store presents a full-screen sheet that displays your app’s subscription bundle offerings. The sheet personalizes the experience by using the customer’s current subscription state to highlight the most relevant bundle plan. Personalization applies only when your app offers multiple bundle subscription tiers.

For more information about subscriptions, see [`bundleSubscriptionGroupID`](./product/subscriptioninfo/renewalinfo/bundlesubscriptiongroupid.md).

## Topics

### Type methods
- [static func subscriptionBundle(String) -> AppStoreMerchandisingKind](./appstoremerchandisingkind/subscriptionbundle%28_%29.md)
  A merchandising kind that displays the subscription bundles in the bundle subscription group you specify.
### Enumerations
- [AppStoreMerchandisingKind.PresentationResult](./appstoremerchandisingkind/presentationresult.md)
  The outcome of presenting the App Store merchandising sheet.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Merchandising
- [static func presentMerchandising(AppStoreMerchandisingKind, from: UIViewController) async throws -> AppStoreMerchandisingKind.PresentationResult](./appstore/presentmerchandising%28_,from%29-hkrd.md)
  Displays a sheet that merchandises your subscription bundles, using the specified view controller.
- [static func presentMerchandising(AppStoreMerchandisingKind, from: NSWindow) async throws -> AppStoreMerchandisingKind.PresentationResult](./appstore/presentmerchandising%28_,from%29-8bblo.md)
  Displays a sheet that merchandises your subscription bundles, using the specified window.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/appstoremerchandisingkind)*