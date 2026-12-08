# LanguageModelCapabilities

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

A set of capabilities that a language model provides.

**Availability**:
- iOS 27.0+
- iPadOS 27.0+
- Mac Catalyst 27.0+
- macOS 27.0+
- tvOS 27.0+
- visionOS 27.0+
- watchOS 27.0+

## Declaration

```swift
struct LanguageModelCapabilities
```

## Overview

Use this to declare what your model can do, like tool calling and guided generation:

```swift
struct MyLanguageModel: LanguageModel {
    var capabilities: LanguageModelCapabilities {
        LanguageModelCapabilities([
            .toolCalling,
            .guidedGeneration,
            .reasoning
        ])
    }
}
```

Inspect [`capabilities`](./languagemodel/capabilities.md) ahead of time to detect what the model supports before performing the request:

```swift
// Before prompting the model with a generable type, check whether it
// supports guided generation.
if selectedModel.capabilities.contains(.guidedGeneration) {
    let response = try await session.respond(to: "...", generating: MySchema.self)
}
```

When a model doesn’t support a capability, the framework can refuse to dispatch incompatible requests to the executor and throw an [`LanguageModelError.unsupportedCapability(_:)`](./languagemodelerror/unsupportedcapability%28_%29.md) error instead.

## Topics

### Creating an instance
- [init([LanguageModelCapabilities.Capability])](./languagemodelcapabilities/init%28_%29.md)
  Creates a capabilities instance from a list of supported capabilities.
- [LanguageModelCapabilities.Capability](./languagemodelcapabilities/capability.md)
  A capability that a given language model may or may not have.
### Inspecting model capabilities
- [func contains(LanguageModelCapabilities.Capability) -> Bool](./languagemodelcapabilities/contains%28_%29.md)
  Returns a Boolean value that indicates whether the specified capability is supported.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Custom language models
- [Running a Core AI model in a Foundation Models session](./running-a-core-ai-model-in-a-foundation-models-session.md)
  Send requests on device to an open source model you export with Core AI to get a consistent API experience.
- [protocol LanguageModel](./languagemodel.md)
  A protocol that you use to interface with a model.
- [protocol DataAttachmentRepresentable](./dataattachmentrepresentable.md)
  A type that you use as the content of a data attachment.
- [protocol DataEntryRepresentable](./dataentryrepresentable.md)
  A type that a model can produce and represent as a top-level transcript entry.
- [protocol LanguageModelExecutor](./languagemodelexecutor.md)
  A protocol that defines the interface for responding to session requests.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelcapabilities)*