# LanguageModelExecutor

**Framework**: Foundation Models  
**Kind**: protocol  
**Role**: Protocol

A protocol that defines the interface for responding to session requests.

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
protocol LanguageModelExecutor : Sendable
```

## Overview

An executor is the bridge between the framework types and the system that actually generates the tokens, like a server API or a local inference engine. A [`LanguageModel`](./languagemodel.md) pairs with exactly one executor type and the framework instantiates the executor from the [`Configuration`](./languagemodelexecutor/configuration.md) the model provides.

Every request can include preferences that control generation:

- **[`GenerationOptions`](./generationoptions.md)**: Configures the sampling strategy, temperature, and maximum response length.
- **[`ContextOptions`](./contextoptions.md)**: Configures the prompting behavior and thinking effort.

When the framework calls [`respond(to:model:streamingInto:)`](./languagemodelexecutor/respond%28to,model,streaminginto%29.md), handle converting the transcript into the format your model expects and applying generation options. In some cases, you may need to fall back when your model can’t do exactly what was asked, like using temperature to approximate sampling options:

```swift
// Parse generation and context options
func respond(
    to request: LanguageModelExecutorGenerationRequest,
    model: MyLanguageModel,
    streamingInto channel: LanguageModelExecutorGenerationChannel
) async throws {

    // The request includes a sampling set to `greedy`, but your
    // model only uses temperature.
    if request.generationOptions.samplingMode == .greedy {
        // Use the temperature of `0` to approximate the intention.
    }

    // ...
}
```

Use [`LanguageModelExecutorGenerationChannel`](./languagemodelexecutorgenerationchannel.md) to stream incremental events back as generation progresses. You don’t return a value or close the channel explicitly. The channel finishes when the method returns or when an error is thrown.

## Topics

### Pairing a model with an executor
- [init(configuration: Self.Configuration) throws](./languagemodelexecutor/init%28configuration%29.md)
  Creates an executor from a configuration.
- [associatedtype Configuration : Hashable, Sendable](./languagemodelexecutor/configuration.md)
- [protocol LanguageModel](./languagemodel.md)
  A protocol that you use to interface with a model.
### Prewarming the model
- [func prewarm(model: Self.Model, transcript: Transcript)](./languagemodelexecutor/prewarm%28model,transcript%29.md)
  Loads assets into memory or pre-fills caches ahead of a request.
- [associatedtype Model : LanguageModel](./languagemodelexecutor/model.md)
  The model type this executor processes requests for.
### Processing model input and output
- [func respond(to: LanguageModelExecutorGenerationRequest, model: Self.Model, streamingInto: LanguageModelExecutorGenerationChannel) async throws](./languagemodelexecutor/respond%28to,model,streaminginto%29.md)
  Creates a response stream containing deltas.
- [struct LanguageModelExecutorGenerationRequest](./languagemodelexecutorgenerationrequest.md)
  A type that contains the details for a generation request.
- [struct LanguageModelExecutorGenerationChannel](./languagemodelexecutorgenerationchannel.md)
  A type you use to send model output deltas and updates to the framework.

## Relationships

### Inherits From
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)
### Conforming Types
- [PrivateCloudComputeLanguageModel.Executor](./privatecloudcomputelanguagemodel/executor.md)
- [SystemLanguageModel.Executor](./systemlanguagemodel/executor.md)

## See Also

### Custom language models
- [Running a Core AI model in a Foundation Models session](./running-a-core-ai-model-in-a-foundation-models-session.md)
  Send requests on device to an open source model you export with Core AI to get a consistent API experience.
- [protocol LanguageModel](./languagemodel.md)
  A protocol that you use to interface with a model.
- [struct LanguageModelCapabilities](./languagemodelcapabilities.md)
  A set of capabilities that a language model provides.
- [protocol DataAttachmentRepresentable](./dataattachmentrepresentable.md)
  A type that you use as the content of a data attachment.
- [protocol DataEntryRepresentable](./dataentryrepresentable.md)
  A type that a model can produce and represent as a top-level transcript entry.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutor)*