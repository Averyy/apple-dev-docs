# ContextOptions

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

Options that configure details that should appear in the prompt.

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
struct ContextOptions
```

## Mentions

- [Adding server-side intelligence with Private Cloud Compute](./adding-server-side-intelligence-with-private-cloud-compute.md)

## Overview

Create a [`ContextOptions`](./contextoptions.md) structure when you need to bias the model’s behavior by adjusting how the model receives your prompt.

When a property is `nil`, the framework defers to the underlying [`LanguageModel`](./languagemodel.md) to select an appropriate value. Each model, and each version of a given model, may pick a different default, and the framework doesn’t guarantee a specific value or that the value remains stable across OS or model updates.

## Topics

### Creating context options
- [init(includeSchemaInPrompt: Bool?, reasoningLevel: ContextOptions.ReasoningLevel?)](./contextoptions/init%28includeschemainprompt,reasoninglevel%29.md)
  Creates options that control how the model is prompted.
### Configuring the reasoning level
- [var reasoningLevel: ContextOptions.ReasoningLevel?](./contextoptions/reasoninglevel-swift.property.md)
  A value that controls the amount of reasoning the model is allowed to output before producing a response.
- [ContextOptions.ReasoningLevel](./contextoptions/reasoninglevel-swift.enum.md)
  A level of reasoning the model is allowed to output before producing a response.
### Including the schema
- [var includeSchemaInPrompt: Bool?](./contextoptions/includeschemainprompt.md)
  A Boolean value that indicates whether to inject the schema into the prompt to bias the model.

## Relationships

### Conforms To
- [Equatable](../Swift/equatable.md)
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Sessions
- [Managing the context window](./managing-the-context-window.md)
  Optimize your app’s token usage when prompting a model with the Foundation Models framework.
- [class LanguageModelSession](./languagemodelsession.md)
  An object that represents a session that interacts with a language model.
- [struct Instructions](./instructions.md)
  Details you provide that define the model’s intended behavior on prompts.
- [struct GenerationOptions](./generationoptions.md)
  Options that control how the model generates its response to a prompt.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/contextoptions)*