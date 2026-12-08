# SystemLanguageModel

**Framework**: Foundation Models  
**Kind**: class  
**Role**: Class

An on-device Apple Foundation Model capable of text generation tasks.

**Availability**:
- iOS 26.0+
- iPadOS 26.0+
- Mac Catalyst 26.0+
- macOS 26.0+
- visionOS 26.0+

## Declaration

```swift
final class SystemLanguageModel
```

## Mentions

- [Detecting available Apple Foundation Models](./detecting-available-apple-foundation-models.md)
- [Improving the safety of generative model output](./improving-the-safety-of-generative-model-output.md)
- [Adding server-side intelligence with Private Cloud Compute](./adding-server-side-intelligence-with-private-cloud-compute.md)
- [Generating content and performing tasks with Foundation Models](./generating-content-and-performing-tasks-with-foundation-models.md)
- [Managing the context window](./managing-the-context-window.md)

## Overview

The `SystemLanguageModel` refers to the on-device text foundation model that powers Apple Intelligence. Use [`default`](./systemlanguagemodel/default.md) to access the base version of the model and perform general-purpose text generation tasks. To access a specialized version of the model, initialize the model with [`SystemLanguageModel.UseCase`](./systemlanguagemodel/usecase.md) to perform tasks like [`contentTagging`](./systemlanguagemodel/usecase/contenttagging.md). Apple periodically updates `SystemLanguageModel` in routine OS updates to improve the on-device model’s abilities and performance. Currently, there are 3 model versions that align with:

- iOS, iPadOS, macOS, and visionOS **26.0 - 26.3**
- iOS, iPadOS, macOS, visionOS **26.4**
- iOS, iPadOS, macOS, and visionOS **27.0**

For more information about how model versions affect your app, see [Updating prompts for new model versions](./updating-prompts-for-new-model-versions.md).

Before you use the model, you need to verify its availability. Model availability depends on whether the device and region supports Apple Intelligence. For a list of supported devices, see [Apple Intelligence](https://www.apple.com/apple-intelligence/).

Use [`SystemLanguageModel.Availability`](./systemlanguagemodel/availability-swift.enum.md) to change what your app shows to people based on the availability condition:

```swift
struct GenerativeView: View {
    // Create a reference to the system language model.
    private var model = SystemLanguageModel.default

    var body: some View {
        switch model.availability {
        case .available:
            // Show your intelligence UI.
        case .unavailable(.deviceNotEligible):
            // Show an alternative UI.
        case .unavailable(.modelNotReady):
            // The model isn't ready because it's downloading or because
            // of other system reasons.
        case .unavailable(let other):
            // The model is unavailable for an unknown reason.
        }
    }
}
```

## Topics

### Accessing the model
- [static var `default`: SystemLanguageModel](./systemlanguagemodel/default.md)
  The base version of the model.
- [convenience init(useCase: SystemLanguageModel.UseCase, guardrails: SystemLanguageModel.Guardrails)](./systemlanguagemodel/init%28usecase,guardrails%29.md)
  Creates a system language model instance for a specific use case.
- [SystemLanguageModel.UseCase](./systemlanguagemodel/usecase.md)
  A type that represents the use case for prompting.
### Configuring model guardrails
- [SystemLanguageModel.Guardrails](./systemlanguagemodel/guardrails.md)
  A set of controls that flag sensitive content from model input and output.
### Checking model availability
- [var isAvailable: Bool](./systemlanguagemodel/isavailable.md)
  A Boolean value that indicates whether the system is entirely ready.
- [var availability: SystemLanguageModel.Availability](./systemlanguagemodel/availability-swift.property.md)
  The availability of the language model.
- [SystemLanguageModel.Availability](./systemlanguagemodel/availability-swift.enum.md)
  The availability status for a specific system language model.
### Detecting the model variant
- [var variant: SystemLanguageModel.Variant](./systemlanguagemodel/variant-swift.property.md)
  The variant of the on-device model backing this instance.
- [SystemLanguageModel.Variant](./systemlanguagemodel/variant-swift.struct.md)
  The variant of an on-device model.
### Inspecting model capabilities
- [var contextSize: Int](./systemlanguagemodel/contextsize.md)
  The maximum context size in tokens that the model supports.
- [var supportedLanguages: Set<Locale.Language>](./systemlanguagemodel/supportedlanguages.md)
  Languages that the model supports.
- [func supportsLocale(Locale) -> Bool](./systemlanguagemodel/supportslocale%28_%29.md)
  Returns a Boolean value that indicates whether the given locale is supported by the model.
### Specializing the model for tagging
- [Categorizing and organizing data with content tags](./categorizing-and-organizing-data-with-content-tags.md)
  Identify topics, actions, objects, and emotions in input text with a content tagging model.
- [static let contentTagging: SystemLanguageModel.UseCase](./systemlanguagemodel/usecase/contenttagging.md)
  A use case for content tagging.
### Counting tokens
- [func tokenCount(for:)](./systemlanguagemodel/tokencount%28for%29.md)
  Returns the token count for the specified instructions.
### Handling errors
- [SystemLanguageModel.Error](./systemlanguagemodel/error.md)
  An error specific to the on-device system language model.
### Default Implementations
- [LanguageModel Implementations](./systemlanguagemodel/languagemodel-implementations.md)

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
- [class PrivateCloudComputeLanguageModel](./privatecloudcomputelanguagemodel.md)
  A variant of Apple Foundation Models that runs on Private Cloud Compute to provide enhanced capabilities while maintaining privacy guarantees.
- [com.apple.developer.private-cloud-compute](../BundleResources/entitlements/com.apple.developer.private-cloud-compute.md)
  A Boolean value that indicates whether the app can use Private Cloud Compute.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/systemlanguagemodel)*