# PrivateCloudComputeLanguageModel

**Framework**: Foundation Models  
**Kind**: class  
**Role**: Class

A variant of Apple Foundation Models that runs on Private Cloud Compute to provide enhanced capabilities while maintaining privacy guarantees.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
final class PrivateCloudComputeLanguageModel
```

## Mentions

- [Detecting available Apple Foundation Models](./detecting-available-apple-foundation-models.md)
- [Adding server-side intelligence with Private Cloud Compute](./adding-server-side-intelligence-with-private-cloud-compute.md)
- [Analyzing images with multimodal prompting](./analyzing-images-with-multimodal-prompting.md)

## Overview

To use the server-based model that powers Apple Intelligence, you change a single line of code that you apply when creating your [`LanguageModelSession`](./languagemodelsession.md).

```swift
// Create a session with the server-side model.
let session = LanguageModelSession(model: PrivateCloudComputeLanguageModel())
let response = try await session.respond(to: "Analyze this document...")
```

Before using the model, verify its availability. Model availability depends on whether the device and region supports Apple Intelligence. For a list of supported devices, see [Apple Intelligence](https://www.apple.com/apple-intelligence/).

> ❗ **Important**: To develop with PCC you must meet certain eligibility requirements. To learn more and request access to the managed entitlement, see [Accessing Private Cloud Compute](https://developer.apple.com/private-cloud-compute/).

## Topics

### Creating an instance
- [convenience init()](./privatecloudcomputelanguagemodel/init%28%29.md)
  Creates a Private Cloud Compute language model instance.
- [com.apple.developer.private-cloud-compute](../BundleResources/entitlements/com.apple.developer.private-cloud-compute.md)
  A Boolean value that indicates whether the app can use Private Cloud Compute.
### Checking model availability
- [var isAvailable: Bool](./privatecloudcomputelanguagemodel/isavailable.md)
  A Boolean value that indicates whether the system is entirely ready.
- [var availability: PrivateCloudComputeLanguageModel.Availability](./privatecloudcomputelanguagemodel/availability-swift.property.md)
  The availability of the language model.
- [PrivateCloudComputeLanguageModel.Availability](./privatecloudcomputelanguagemodel/availability-swift.enum.md)
  The availability status for a specific PCC language model.
### Getting quota usage
- [var quotaUsage: PrivateCloudComputeLanguageModel.QuotaUsage](./privatecloudcomputelanguagemodel/quotausage-swift.property.md)
  The usage quota for this model.
- [PrivateCloudComputeLanguageModel.QuotaUsage](./privatecloudcomputelanguagemodel/quotausage-swift.struct.md)
  The usage quota state for a Private Cloud Compute language model.
### Inspecting model capabilities
- [var contextSize: Int](./privatecloudcomputelanguagemodel/contextsize.md)
  The maximum context size in tokens supported by the model.
- [var supportedLanguages: Set<Locale.Language>](./privatecloudcomputelanguagemodel/supportedlanguages.md)
  Languages that the model supports.
- [func supportsLocale(Locale) async throws -> Bool](./privatecloudcomputelanguagemodel/supportslocale%28_%29.md)
  Returns a Boolean value that indicates whether the given locale is supported by the model.
### Handling errors
- [PrivateCloudComputeLanguageModel.Error](./privatecloudcomputelanguagemodel/error.md)
  Errors that may occur when using Private Cloud Compute.
### Default Implementations
- [LanguageModel Implementations](./privatecloudcomputelanguagemodel/languagemodel-implementations.md)

## Relationships

### Conforms To
- [Copyable](../Swift/copyable.md)
- [Escapable](../Swift/escapable.md)
- [LanguageModel](./languagemodel.md)
- [Observable](../Observation/observable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Apple Foundation Models
- [Detecting available Apple Foundation Models](./detecting-available-apple-foundation-models.md)
  Discover which Apple Foundation Models your app can use across devices and platforms.
- [Adding server-side intelligence with Private Cloud Compute](./adding-server-side-intelligence-with-private-cloud-compute.md)
  Access a larger context window and stronger reasoning by routing session requests through Private Cloud Compute.
- [class SystemLanguageModel](./systemlanguagemodel.md)
  An on-device Apple Foundation Model capable of text generation tasks.
- [com.apple.developer.private-cloud-compute](../BundleResources/entitlements/com.apple.developer.private-cloud-compute.md)
  A Boolean value that indicates whether the app can use Private Cloud Compute.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/privatecloudcomputelanguagemodel)*