# StoreKit views

**Framework**: StoreKit  
**Role**: API Collection

Display a customizable Apple In-App Purchase store using StoreKit views for SwiftUI.

## Overview

The StoreKit views APIs provide UI to help you build a store for your Apple In-App Purchases, and provide a way for customers to complete the purchase. The views support localization, so your customers see the product names, descriptions, and prices appropriate to their App Store storefront.

> **Related session from WWDC23**:  Session 10013: [Meet StoreKit for SwiftUI](https://developer.apple.com/videos/play/wwdc2023/10013)

StoreKit manages the layouts across all platforms, so the views look great on any device. You can use SwiftUI APIs to customize how the views integrate with your app.

To use StoreKit views, configure your Apple In-App Purchase metadata in App Store Connect, or in a StoreKit configuration file in Xcode if you’re testing your app. Next, create the views using [`StoreView`](./storeview.md), [`ProductView`](./productview.md), or [`SubscriptionStoreView`](./subscriptionstoreview.md). Finally, customize the default views to match your app by using your own icons, backgrounds, and other styling. Use [Previews in Xcode](../SwiftUI/previews-in-xcode.md) to see your progress as you iterate on your design.

For more information on configuring your Apple In-App Purchase metadata, see [Manage Apple In-App Purchases](https://help.apple.com/app-store-connect/#/devae49fb316). For more information on StoreKit configuration files in Xcode, see [Setting up StoreKit Testing in Xcode](../Xcode/setting-up-storekit-testing-in-xcode.md).

## Topics

### Merchandising Apple In-App Purchases, subscriptions, and offers
- [struct ProductView](./productview.md)
  A view that merchandises an individual Apple In-App Purchase product.
- [struct StoreView](./storeview.md)
  A view that merchandises a collection of Apple In-App Purchase products.
- [struct SubscriptionStoreView](./subscriptionstoreview.md)
  A view that merchandises a collection of auto-renewable subscription options that belong to the same subscription group.
- [struct SubscriptionOfferView](./subscriptionofferview.md)
- [Backyard Birds: Building an app with SwiftData and widgets](../SwiftUI/backyard-birds-sample.md)
  Create an app with persistent data, interactive widgets, and an all new in-app purchase experience.
### Styling product views
- [func productViewStyle(some ProductViewStyle) -> some View
](../SwiftUI/view/productviewstyle%28_%29.md)
  Sets the style for In-App Purchase product views within a view.
- [func productIconBorder() -> some View
](../SwiftUI/view/producticonborder%28%29.md)
  Adds a standard border to an in-app purchase product’s icon .
- [protocol ProductViewStyle](./productviewstyle.md)
  A type that specifies the appearance and interaction of Apple In-App Purchase products within the view hierarchy.
- [struct ProductViewStyleConfiguration](./productviewstyleconfiguration.md)
  The properties of an Apple In-App Purchase product for use by custom product view styles.
### Styling subscription store controls
- [func subscriptionStoreControlStyle(some SubscriptionStoreControlStyle) -> some View
](../SwiftUI/view/subscriptionstorecontrolstyle%28_%29.md)
  Sets the control style for subscription store views within a view.
- [func subscriptionStoreControlStyle<S>(S, placement: S.Placement) -> some View
](../SwiftUI/view/subscriptionstorecontrolstyle%28_,placement%29.md)
  Sets the control style and control placement for subscription store views within a view.
- [protocol SubscriptionStoreControlStyle](./subscriptionstorecontrolstyle.md)
  A type that specifies the appearance and interaction of controls in the subscription store view instances within the view hierarchy.
- [struct SubscriptionStoreControlStyleConfiguration](./subscriptionstorecontrolstyleconfiguration.md)
  The properties of a subscription store control that includes the list of auto-renewable subscriptions to merchandise.
- [protocol SubscriptionStoreControlPlacement](./subscriptionstorecontrolplacement.md)
  A type that specifies the placement of a subscription control in a subscription store view.
### Styling subscription offer views
- [struct AutomaticSubscriptionOfferViewStyle](./automaticsubscriptionofferviewstyle.md)
- [struct CompactSubscriptionOfferViewStyle](./compactsubscriptionofferviewstyle.md)
- [struct SubscriptionOfferViewStyleConfiguration](./subscriptionofferviewstyleconfiguration.md)
- [protocol SubscriptionOfferViewStyle](./subscriptionofferviewstyle.md)
### Configuring subscription store controls
- [func subscriptionStoreControlIcon(icon: (Product, Product.SubscriptionInfo) -> some View) -> some View
](../SwiftUI/view/subscriptionstorecontrolicon%28icon%29.md)
  Sets a view to use to decorate individual subscription options within a subscription store view.
- [func subscriptionStorePickerItemBackground(some ShapeStyle) -> some View
](../SwiftUI/view/subscriptionstorepickeritembackground%28_%29.md)
  Sets the background style for picker items of the subscription store view instances within a view.
- [func subscriptionStorePickerItemBackground(some ShapeStyle, in: some Shape) -> some View
](../SwiftUI/view/subscriptionstorepickeritembackground%28_,in%29.md)
  Sets the background shape and style for subscription store view picker items within a view.
- [func subscriptionStoreButtonLabel(SubscriptionStoreButtonLabel) -> some View
](../SwiftUI/view/subscriptionstorebuttonlabel%28_%29.md)
  Configures subscription store view instances within a view to use the provided button label.
- [struct SubscriptionStoreButtonLabel](./subscriptionstorebuttonlabel.md)
  The label of the subscribe button that a subscription store view uses.
### Creating custom subscription store control styles
- [struct SubscriptionStoreButton](./subscriptionstorebutton.md)
  A button for subscribing to an in-app subscription with a localized label and optional caption.
- [struct SubscriptionStorePicker](./subscriptionstorepicker.md)
  A composite control with a picker for selecting a subscription option and a button for confirming the subscription.
- [struct SubscriptionStorePickerOption](./subscriptionstorepickeroption.md)
  A subscription option within a subscription picker control.
### Declaring the structure of a subscription store
- [struct SubscriptionOptionGroup](./subscriptionoptiongroup.md)
  A group of subscription options that includes optional views for labels and marketing content.
- [struct SubscriptionOptionGroupSet](./subscriptionoptiongroupset.md)
  A set of groups of subscription options that include optional views for labels and marketing content.
- [struct SubscriptionPeriodGroupSet](./subscriptionperiodgroupset.md)
- [struct SubscriptionPricingModelGroupSet](./subscriptionpricingmodelgroupset.md)
  A set of subscription option groups, where each group represents subscriptions merchandised with a common pricing model.
- [struct SubscriptionBillingPlanTypeGroupSet](./subscriptionbillingplantypegroupset.md)
  A set of subscription option groups, where each group represents subscriptions merchandised with a common billing plan type.
- [struct SubscriptionOptionSection](./subscriptionoptionsection.md)
- [protocol StoreContent](./storecontent.md)
  A type that represents the content of a store.
- [struct StoreContentBuilder](./storecontentbuilder.md)
  A result builder that creates store content from closures that you provide.
### Styling subscription option groups
- [func subscriptionStoreOptionGroupStyle(some SubscriptionOptionGroupStyle) -> some View
](../SwiftUI/view/subscriptionstoreoptiongroupstyle%28_%29.md)
  Sets the style subscription store views within this view use to display groups of subscription options.
- [func subscriptionStoreOptionGroupStyle(some SubscriptionOptionGroupStyle) -> some StoreContent](./storecontent/subscriptionstoreoptiongroupstyle%28_%29.md)
- [protocol SubscriptionOptionGroupStyle](./subscriptionoptiongroupstyle.md)
### Adding backgrounds to subscription stores
- [func containerBackground<S>(S, for: ContainerBackgroundPlacement) -> some View
](../SwiftUI/view/containerbackground%28_,for%29.md)
  Sets the container background of the enclosing container using a view.
- [func containerBackground<V>(for: ContainerBackgroundPlacement, alignment: Alignment, content: () -> V) -> some View
](../SwiftUI/view/containerbackground%28for,alignment,content%29.md)
  Sets the container background of the enclosing container using a view.
- [func subscriptionStoreControlBackground(some ShapeStyle) -> some View
](../SwiftUI/view/subscriptionstorecontrolbackground%28_%29-7jxa9.md)
  Set a shape style to use for the background of subscription store view controls within the view.
- [func subscriptionStoreControlBackground(SubscriptionStoreControlBackground) -> some View
](../SwiftUI/view/subscriptionstorecontrolbackground%28_%29-7ev89.md)
  Set a standard effect to use for the background of subscription store view controls within the view.
- [static var subscriptionStore: ContainerBackgroundPlacement](../SwiftUI/containerbackgroundplacement/subscriptionstore.md)
  An automatic placement within a subscription store view, based on the view’s context.
- [static var subscriptionStoreHeader: ContainerBackgroundPlacement](../SwiftUI/containerbackgroundplacement/subscriptionstoreheader.md)
  A background placement behind the marketing content of a subscription store view.
- [static var subscriptionStoreFullHeight: ContainerBackgroundPlacement](../SwiftUI/containerbackgroundplacement/subscriptionstorefullheight.md)
  A background placement that spans the full height of a subscription store view.
- [struct SubscriptionStoreControlBackground](./subscriptionstorecontrolbackground.md)
### Configuring accessory buttons
- [func storeButton(Visibility, for: StoreButtonKind...) -> some View
](../SwiftUI/view/storebutton%28_,for%29.md)
  Specifies the visibility of auxiliary buttons that store view and subscription store view instances may use.
- [func subscriptionStoreSignInAction((() -> ())?) -> some View
](../SwiftUI/view/subscriptionstoresigninaction%28_%29.md)
  Adds an action to perform when a person uses the sign-in button on a subscription store view within a view.
- [struct StoreButtonKind](./storebuttonkind.md)
  A button to display in a store view or subscription store view.
- [struct SubscriptionOfferViewButtonKind](./subscriptionofferviewbuttonkind.md)
### Configuring the subscription store policies
- [func subscriptionStorePolicyDestination(for: SubscriptionStorePolicyKind, destination: () -> some View) -> some View
](../SwiftUI/view/subscriptionstorepolicydestination%28for,destination%29.md)
  Configures a view as the destination for a policy button action in subscription store views.
- [func subscriptionStorePolicyDestination(url: URL, for: SubscriptionStorePolicyKind) -> some View
](../SwiftUI/view/subscriptionstorepolicydestination%28url,for%29.md)
  Configures a URL as the destination for a policy button action in subscription store views.
- [func subscriptionStorePolicyForegroundStyle(some ShapeStyle) -> some View
](../SwiftUI/view/subscriptionstorepolicyforegroundstyle%28_%29.md)
  Sets the style for the terms of service and privacy policy buttons within a subscription store view.
- [func subscriptionStorePolicyForegroundStyle(some ShapeStyle, some ShapeStyle) -> some View
](../SwiftUI/view/subscriptionstorepolicyforegroundstyle%28_,_%29.md)
  Sets the primary and secondary style for the terms of service and privacy policy buttons within a subscription store view.
- [struct SubscriptionStorePolicyKind](./subscriptionstorepolicykind.md)
  The type of policy, such as the terms of service or privacy policies.
### Selecting subscription offers
- [func subscriptionPromotionalOffer(offer: (Product, Product.SubscriptionInfo) -> Product.SubscriptionOffer?, signature: (Product, Product.SubscriptionInfo, Product.SubscriptionOffer) async throws -> Product.SubscriptionOffer.Signature) -> some View
](../SwiftUI/view/subscriptionpromotionaloffer%28offer,signature%29.md)
  Selects a promotional offer to apply to a purchase a customer makes from a subscription store view.
- [func preferredSubscriptionOffer((Product, Product.SubscriptionInfo, [Product.SubscriptionOffer]) -> Product.SubscriptionOffer?) -> some View
](../SwiftUI/view/preferredsubscriptionoffer%28_%29.md)
  Selects a subscription offer to apply to a purchase that a customer makes from a subscription store view, a store view, or a product view.
- [func offerCodeRedemption(isPresented: Binding<Bool>, onCompletion: (Result<Void, any Error>) -> Void) -> some View
](../SwiftUI/view/offercoderedemption%28ispresented,oncompletion%29.md)
### Choosing pricing terms
- [func preferredSubscriptionPricingTerms((Product, SubscriptionInfo) -> SubscriptionInfo.PricingTerms?) -> some View
](../SwiftUI/view/preferredsubscriptionpricingterms%28_%29.md)
- [func preferredSubscriptionPricingTerms((Product, SubscriptionInfo) -> SubscriptionInfo.PricingTerms?) -> some StoreContent](./storecontent/preferredsubscriptionpricingterms%28_%29.md)
  Sets the pricing terms that the store uses to merchandise the subscription options within this store content.
### Inviting people to a group
- [Supporting multiseat purchases in your app](./supporting-multiseat-purchases-in-your-app.md)
  Configure, merchandise, and sell subscriptions that people buy for a group or that organizations buy in volume, and grant access to every seat.
- [func multiSeatInvitationBehavior(MultiSeatInvitationBehavior) -> some View
](../SwiftUI/view/multiseatinvitationbehavior%28_%29.md)
  Sets the behavior of the Apple-owned invitation sheet that appears after a customer purchases a multi-seat subscription from a StoreKit view.
- [struct MultiSeatInvitationBehavior](./multiseatinvitationbehavior.md)
  The behavior of the invitation sheet that the system presents after a customer buys a multiseat subscription in a StoreKit view.
### Configuring purchase options and product descriptions
- [func inAppPurchaseOptions(((Product) async -> Set<Product.PurchaseOption>)?) -> some View
](../SwiftUI/view/inapppurchaseoptions%28_%29.md)
  Add a function to call before initiating a purchase from StoreKit view within this view, providing a set of options for the purchase.
- [func productDescription(Visibility) -> some View
](../SwiftUI/view/productdescription%28_%29.md)
  Configure the visibility of labels displaying an in-app purchase product description within the view.
### Responding to store events
- [func onInAppPurchaseStart(perform: ((Product) async -> ())?) -> some View
](../SwiftUI/view/oninapppurchasestart%28perform%29.md)
  Add an action to perform when a user triggers the purchase button on a StoreKit view within this view.
- [func onInAppPurchaseCompletion(perform: ((Product, Result<Product.PurchaseResult, any Error>) async -> ())?) -> some View
](../SwiftUI/view/oninapppurchasecompletion%28perform%29.md)
  Add an action to perform when a purchase initiated from a StoreKit view within this view completes.
### Loading StoreKit data
- [func storeProductTask(for: Product.ID, priority: TaskPriority, action: (Product.TaskState) async -> ()) -> some View
](../SwiftUI/view/storeproducttask%28for,priority,action%29.md)
  Declares the view as dependent on an In-App Purchase product and returns a modified view.
- [func storeProductsTask(for: some Collection<String> & Equatable & Sendable, priority: TaskPriority, action: (Product.CollectionTaskState) async -> ()) -> some View
](../SwiftUI/view/storeproductstask%28for,priority,action%29.md)
  Declares the view as dependent on a collection of In-App Purchase products and returns a modified view.
- [func currentEntitlementTask(for: String, priority: TaskPriority, action: (EntitlementTaskState<VerificationResult<Transaction>?>) async -> ()) -> some View
](../SwiftUI/view/currententitlementtask%28for,priority,action%29.md)
  Declares the view as dependent on the entitlement of an In-App Purchase product, and returns a modified view.
- [func subscriptionStatusTask(for: String, priority: TaskPriority, action: (EntitlementTaskState<[Product.SubscriptionInfo.Status]>) async -> ()) -> some View
](../SwiftUI/view/subscriptionstatustask%28for,priority,action%29.md)
  Declares the view as dependent on the status of an auto-renewable subscription group, and returns a modified view.
- [Product.CollectionTaskState](./product/collectiontaskstate.md)
  The state of a task that loads a collection of products in the background.
- [Product.TaskState](./product/taskstate.md)
  The state of a task that loads a product in the background.
- [enum EntitlementTaskState](./entitlementtaskstate.md)
  The state of an entitlement task.
### Requesting a refund
- [func refundRequestSheet(for: Transaction.ID, isPresented: Binding<Bool>, onDismiss: ((Result<Transaction.RefundRequestStatus, Transaction.RefundRequestError>) -> ())?) -> some View
](../SwiftUI/view/refundrequestsheet%28for,ispresented,ondismiss%29.md)
  Display the refund request sheet for the given transaction.

## See Also

### Apple In-App Purchase merchandising
- [Merchandising subscription bundles in your app](./merchandising-bundles.md)
  Offer a subscription bundle in your app with the same StoreKit APIs that support any auto-renewable subscription.
- [Merchandising subscription suites in your app](./merchandising-suites.md)
  Offer a subscription that entitles a customer to your service in several of your apps, with the same StoreKit APIs that support any auto-renewable subscription.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/storekit-views)*