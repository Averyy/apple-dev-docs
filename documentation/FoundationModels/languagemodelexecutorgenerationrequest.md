# LanguageModelExecutorGenerationRequest

**Framework**: Foundation Models  
**Kind**: struct  
**Role**: Structure

A type that contains the details for a generation request.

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
struct LanguageModelExecutorGenerationRequest
```

## Overview

A generation request is the input payload that [`respond(to:model:streamingInto:)`](./languagemodelexecutor/respond%28to,model,streaminginto%29.md) handles. It bundles everything the executor needs to translate a framework call into a backend request, like the conversation so far, what tools are available, and so on.

## Topics

### Creating a generation request
- [init(id: UUID, transcript: Transcript, enabledTools: [Transcript.ToolDefinition], schema: GenerationSchema?, generationOptions: GenerationOptions, contextOptions: ContextOptions, metadata: [String : any ConvertibleToGeneratedContent])](./languagemodelexecutorgenerationrequest/init%28id,transcript,enabledtools,schema,generationoptions,contextoptions,metadata%29.md)
  Creates a generation request.
### Configuring a generation request
- [var id: UUID](./languagemodelexecutorgenerationrequest/id.md)
  A request id for logging and tracing purposes.
- [var metadata: [String : GeneratedContent]](./languagemodelexecutorgenerationrequest/metadata.md)
  Metadata to attach to the request.
- [var contextOptions: ContextOptions](./languagemodelexecutorgenerationrequest/contextoptions.md)
  Settings that configure how the model is prompted.
- [var enabledToolDefinitions: [Transcript.ToolDefinition]](./languagemodelexecutorgenerationrequest/enabledtooldefinitions.md)
  The subset of tool definitions that the model is allowed to call.
- [var generationOptions: GenerationOptions](./languagemodelexecutorgenerationrequest/generationoptions.md)
  Generation options that control sampling behavior.
- [var schema: GenerationSchema?](./languagemodelexecutorgenerationrequest/schema.md)
  An optional schema dictating the required output format.
- [var transcript: Transcript](./languagemodelexecutorgenerationrequest/transcript.md)
  A transcript to generate the next entry for.

## Relationships

### Conforms To
- [Sendable](../Swift/sendable.md)
- [SendableMetatype](../Swift/sendablemetatype.md)

## See Also

### Processing model input and output
- [func respond(to: LanguageModelExecutorGenerationRequest, model: Self.Model, streamingInto: LanguageModelExecutorGenerationChannel) async throws](./languagemodelexecutor/respond%28to,model,streaminginto%29.md)
  Creates a response stream containing deltas.
- [struct LanguageModelExecutorGenerationChannel](./languagemodelexecutorgenerationchannel.md)
  A type you use to send model output deltas and updates to the framework.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutorgenerationrequest)*