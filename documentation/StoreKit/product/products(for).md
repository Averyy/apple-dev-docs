# products(for:)

**Framework**: StoreKit  
**Kind**: method  
**Role**: Type Method

Requests product data from the App Store.

**Availability**:
- iOS 15.0+
- iPadOS 15.0+
- Mac Catalyst 15.0+
- macOS 12.0+
- tvOS 15.0+
- visionOS 1.0+
- watchOS 8.0+

## Declaration

```swift
static func products<Identifiers>(for identifiers: Identifiers) async throws -> [Product] where Identifiers : Collection, Identifiers.Element == String
```

## Mentions

- [Merchandising subscription bundles in your app](../merchandising-bundles.md)
- [Merchandising subscription suites in your app](../merchandising-suites.md)
- [Testing a subscription bundle or suite in Xcode](../testing-a-subscription-bundle-or-suite-in-xcode.md)

## Return Value

An array of products, returned from the App Store.

## Discussion

Use this method to get an instance of [`Product`](../product.md). Your app must have its product identifiers available to provide them to this function. The following example illustrates requesting two products using hard-coded identifiers.

```swift
let productIdentifiers = ["com.example.productA", "com.example.productB"]
let appProducts = try await Product.products(for: productIdentifiers)
```

You initially create product identifiers when you configure Apple In-App Purchases in App Store Connect; for more information, see [Create an Apple In-App Purchase](https://help.apple.com/app-store-connect/#/devae49fb316). Your app can store or retrieve product identifiers in several ways, such as embedding the identifiers in the app bundle, or fetching them from your server.

Pass the identifier of any kind of in-app purchase, including a subscription bundle or a subscription suite. Their identifiers behave like any other product identifier here, so you can request them alongside your other products in a single call. You can also pass the value of [`bundleProductID`](../transaction/bundleproductid.md) to request the bundle or suite a transaction belongs to. For more information on requesting bundle and suite product information, see [Request bundle product information](../merchandising-bundles.md#Request-bundle-product-information) and [Request a suite product](../merchandising-suites.md#Request-a-suite-product).

If any identifiers are invalid or the App Store can’t find them, the App Store excludes them from the return value. The [`products(for:)`](./products%28for%29.md) function can throw a [`StoreKitError`](../storekiterror.md) for system-related errors.

### Determine which products the App Store returns

Query the App Store before you display your app’s store UI, and build that UI from the products this method returns rather than from your local list of identifiers. This approach means customers only see products that are actually available for them to purchase. Compare the identifiers in the return value against the identifiers you requested to find the ones that the App Store didn’t return.

> ❗ **Important**:  Because the return value omits products instead of reporting an error for them, a missing product and a wrong identifier look identical. Compare the identifiers you receive against the identifiers you requested when you need to tell them apart.

Which products the App Store returns is based on the environment.

In production, the App Store returns a product only when it’s cleared for sale and approved by app review. An identifier that’s correct but belongs to a product still in review, or one you haven’t cleared for sale, is absent from the return value — the same as an identifier that doesn’t exist. Check the product’s state in App Store Connect before concluding that the identifier is wrong.

In the sandbox environment, neither requirement applies. The App Store returns a product that isn’t cleared for sale and isn’t through app review, as long as it has a valid price and at least one localization. A product that’s missing either is absent from the return value.

An identifier can also be missing from the return value because it’s misspelled, belongs to a different app, or someone deleted the product in App Store Connect.

> 💡 **Tip**: Use a single request to fetch a large volume of products.

## Parameters

- `identifiers`: A collection of unique Apple In-App Purchase product identifiers that you previously configured in App Store Connect. StoreKit ignores any duplicate identifiers in the collection.


---

*[View on Apple Developer](https://developer.apple.com/documentation/storekit/product/products(for:))*