# respond(to:model:streamingInto:)

**Framework**: Foundation Models  
**Kind**: method  
**Role**: Instance Method  
**Required**: Yes

Creates a response stream containing deltas.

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
nonisolated(nonsending)
func respond(to request: LanguageModelExecutorGenerationRequest, model: Self.Model, streamingInto channel: LanguageModelExecutorGenerationChannel) async throws
```

## Discussion

> **Note**: If the model declares that it does not have a given capability via [`capabilities`](../languagemodel/capabilities.md), then the system will automatically throw an error instead of invoking this method. You do not need to manually validate the request for any functionality captured by [`LanguageModelCapabilities`](../languagemodelcapabilities.md).

## Parameters

- `request`: The generation request.
- `model`: The model instance for this request, providing live model state.
- `channel`: A channel used to send events.

## See Also

### Processing model input and output
- [struct LanguageModelExecutorGenerationRequest](../languagemodelexecutorgenerationrequest.md)
  A type that contains the details for a generation request.
- [struct LanguageModelExecutorGenerationChannel](../languagemodelexecutorgenerationchannel.md)
  A type you use to send model output deltas and updates to the framework.


---

*[View on Apple Developer](https://developer.apple.com/documentation/foundationmodels/languagemodelexecutor/respond(to:model:streaminginto:))*